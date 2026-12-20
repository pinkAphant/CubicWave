#!/usr/bin/env python3
"""Score every v6 Stage-2 program straight from `stage2_train.jsonl` with the strict v7 scorer.

Uses the same bpy worker and `grpo_reward_v6.score_metrics_bundle` as `tools/rescore_fixed.py`.
Each program is scored once, from its full-spec row (the one with `Target bounding-box extents`).
The 5,066 synthetic repair rows (`REQUIRED GEOMETRIC ADJUSTMENTS`, made by
`build_v6_dataset.make_single_turn_repair_rows`) are not programs and are skipped.

  hf download pifreak/cubicwave-sand3d-v6 data/stage2_train.jsonl --repo-type dataset --local-dir data_v6_hub
  python tools/rescore_v6_stage2.py --data data_v6_hub/data/stage2_train.jsonl --workers 6

Writes renders/v6_screen/scores.jsonl (one line per program, appended as batches finish, so a rerun
resumes) and renders/v6_screen/report.json.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import rescore_fixed as RF  # noqa: E402
from build_v7_rows import box_error  # noqa: E402

REPAIR_MARK = "REQUIRED GEOMETRIC ADJUSTMENTS"
PHYS_TOKENS = ("zfight", "floating island", "disconnected", "wafer")
SPEC_LINE_HEADS = (
    "Target bounding-box extents (sorted mm): ",
    "Required named joints (`s3d.joint`): ",
    "Articulation: ",
    "Triangle budget: ",
    "Write the complete `sand3d` Python module",
)
ID_RE = re.compile(r"^Piece ID: `([^`]+)`")
CODE_RE = re.compile(r"```(?:python)?\s*\n([\s\S]*?)```")
DIMS_RE = re.compile(r"^Target bounding-box extents \(sorted mm\): (.+?) mm \(floor seated at z = 0\)$", re.M)
JOINTS_RE = re.compile(r"^Required named joints \(`s3d\.joint`\): (.+)$", re.M)
TRI_RE = re.compile(r"^Triangle budget: <= (\d+) tris$", re.M)


def code_hash(code: str) -> str:
    return hashlib.sha1(code.strip().encode("utf-8")).hexdigest()


def parse_row(row: dict) -> dict | None:
    """Piece id, row kind (repair / work_order / full / terse), brief, spec fields and program of one v6 row."""
    msgs = row.get("messages") or []
    user = next((m["content"] for m in msgs if m.get("role") == "user"), "")
    asst = next((m["content"] for m in msgs if m.get("role") == "assistant"), "")
    m_id = ID_RE.match(user)
    m_code = CODE_RE.search(asst)
    if not m_id or not m_code:
        return None
    pid = m_id.group(1)
    code = m_code.group(1).rstrip("\n")
    if REPAIR_MARK in user:
        return {"id": pid, "kind": "repair", "code": code}
    b0 = user.find("\nBrief: ")
    brief = ""
    if b0 >= 0:
        rest = user[b0 + len("\nBrief: ") :]
        cut = min((i for i in (rest.find("\n" + h) for h in SPEC_LINE_HEADS) if i >= 0), default=len(rest))
        brief = rest[:cut].strip()
    m_dims = DIMS_RE.search(user)
    if brief.startswith("Work order:"):
        kind = "work_order"
    elif m_dims:
        kind = "full"
    else:
        kind = "terse"
    m_j = JOINTS_RE.search(user)
    m_t = TRI_RE.search(user)
    return {
        "id": pid,
        "kind": kind,
        "code": code,
        "prompt": brief,
        "dims_mm": [float(x) for x in m_dims.group(1).split(" x ")] if m_dims else None,
        "joints": [j.strip() for j in m_j.group(1).split(",")] if m_j else [],
        "tri_budget": int(m_t.group(1)) if m_t else None,
    }


def read_jsonl(path: Path) -> list[dict]:
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def programs_from_rows(rows: list[dict]) -> tuple[dict[str, dict], Counter]:
    """id -> spec + code from the first full-spec row of each piece."""
    kinds: Counter = Counter()
    progs: dict[str, dict] = {}
    for row in rows:
        p = parse_row(row)
        kinds[p["kind"] if p else "unparsed"] += 1
        if p and p["kind"] == "full" and p["id"] not in progs:
            progs[p["id"]] = p
    return progs, kinds


def strict_fail_reasons(score: dict) -> list[str]:
    """Empty list = passes the v7 bar: reward >= 0.85, no z-fight / floating / disconnected / wafer, box error <= 5%."""
    fails = []
    reasons = score.get("reasons") or []
    for tok in PHYS_TOKENS:
        if any(tok in r for r in reasons):
            fails.append(tok.replace(" ", "_"))
    if box_error(score) > 0.05:
        fails.append("box_error")
    if float(score.get("new", 0.0)) < 0.85:
        fails.append("low_reward")
    return fails


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data_v6_hub/data/stage2_train.jsonl")
    ap.add_argument("--out", default="renders/v6_screen")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--batch", type=int, default=15)
    ap.add_argument("--python", default=RF.default_py())
    ap.add_argument("--limit", type=int, default=0, help="score only the first N programs (0 = all)")
    args = ap.parse_args()

    data = Path(args.data)
    out = ROOT / args.out
    out.mkdir(parents=True, exist_ok=True)
    scores_p = out / "scores.jsonl"

    progs, kinds = programs_from_rows(read_jsonl(data))
    done = {json.loads(l)["id"] for l in scores_p.read_text(encoding="utf-8").splitlines() if l.strip()} if scores_p.is_file() else set()
    todo = [pid for pid in progs if pid not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(progs)} programs in {data} ({dict(kinds)}); {len(done)} already scored, {len(todo)} to score", flush=True)

    worker = RF.bpy_worker_source()
    batches = [todo[k : k + args.batch] for k in range(0, len(todo), args.batch)]

    def go(batch: list[str]) -> list[dict]:
        items = [({"prompt": progs[i]["prompt"], "dims_mm": progs[i]["dims_mm"], "joints": progs[i]["joints"],
                   "tri_budget": progs[i]["tri_budget"]}, progs[i]["code"]) for i in batch]
        rows = []
        for i, s in zip(batch, RF.score_codes(worker, args.python, items)):
            fails = strict_fail_reasons(s)
            rows.append({"id": i, "code_sha1": code_hash(progs[i]["code"]), "pass": not fails, "fail": fails, **s})
        return rows

    with scores_p.open("a", encoding="utf-8", newline="\n") as f, ThreadPoolExecutor(args.workers) as ex:
        n = 0
        for rows in ex.map(go, batches):
            for row in rows:
                f.write(json.dumps(row) + "\n")
            f.flush()
            n += len(rows)
            print(f"{n}/{len(todo)} scored", flush=True)

    scored = read_jsonl(scores_p)
    fail_counts = Counter(r for s in scored for r in s["fail"])
    report = {
        "data": str(data),
        "row_kinds": dict(kinds),
        "programs": len(progs),
        "scored": len(scored),
        "pass": sum(s["pass"] for s in scored),
        "fail": sum(not s["pass"] for s in scored),
        "fail_reasons": dict(fail_counts),
    }
    (out / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
