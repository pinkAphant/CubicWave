#!/usr/bin/env python3
"""Build the screened v7 Stage-2 file: v6 Stage-2 rows whose program passed `rescore_v6_stage2.py`, then the v7 rows.

For each passing v6 program it keeps at most 2 rows, like v7: the first full-spec row and the first terse row,
and only rows whose program matches the scored one. It drops the synthetic repair rows, the work-order rows,
programs that failed or were never scored, the 50 bench ids, and v6 ids that the v7 file also has (v7 wins).

  python tools/build_v7_screened_s2.py --data data_v6_hub/data/stage2_train.jsonl

Writes renders/v7_s2/stage2_train_v7_screened.jsonl and renders/v7_s2/build_report.json, and prints
the step count and the H200 time for the launch.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from rescore_v6_stage2 import code_hash, parse_row, read_jsonl  # noqa: E402

# Measured on HF h200 (jobs sand3d-v6-qwen4-full-v2 Dec 7, sand3d-v7-qwen4-sft Dec 13): boot + model load ~9 min,
# stage 1 (1,816 rows) 24.1-25.8 min, stage 2 7.38-7.49 s per 8-row step with evals, final eval + upload ~4 min.
BOOT_MIN, STAGE1_MIN, S2_SEC_PER_STEP, TAIL_MIN = 9.0, 26.0, 7.49, 4.0
ROWS_PER_STEP = 8  # per_device_train_batch_size 1 x gradient_accumulation_steps 8 (stage "b")


def bench_ids() -> set[str]:
    ids: set[str] = set()
    for f in (ROOT / "renders" / "bench_v6").glob("*.jsonl"):
        ids |= {json.loads(l).get("id") for l in f.read_text(encoding="utf-8").splitlines() if l.strip()}
    return ids


def v7_ids(rows: list[dict]) -> set[str]:
    out = set()
    for r in rows:
        user = next((m["content"] for m in r["messages"] if m.get("role") == "user"), "")
        if user.startswith("Piece ID: `"):
            out.add(user.split("`", 2)[1])
    return out


def screen(v6_rows: list[dict], scores: dict[str, dict], skip_ids: set[str]) -> tuple[list[dict], Counter]:
    kept: list[dict] = []
    stats: Counter = Counter()
    have: set[tuple[str, str]] = set()
    for row in v6_rows:
        p = parse_row(row)
        if p is None:
            stats["dropped_unparsed"] += 1
            continue
        if p["kind"] in ("repair", "work_order"):
            stats[f"dropped_{p['kind']}"] += 1
            continue
        if p["id"] in skip_ids:
            stats["dropped_bench_or_in_v7"] += 1
            continue
        s = scores.get(p["id"])
        if s is None:
            stats["dropped_unscored"] += 1
            continue
        if not s["pass"]:
            stats["dropped_failed_program"] += 1
            continue
        if code_hash(p["code"]) != s["code_sha1"]:
            stats["dropped_code_differs_from_scored"] += 1
            continue
        if (p["id"], p["kind"]) in have:
            stats["dropped_extra_copy"] += 1
            continue
        have.add((p["id"], p["kind"]))
        kept.append({"messages": row["messages"]})
        stats[f"kept_{p['kind']}"] += 1
    stats["kept_programs"] = len({pid for pid, _ in have})
    return kept, stats


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data_v6_hub/data/stage2_train.jsonl")
    ap.add_argument("--scores", default="renders/v6_screen/scores.jsonl")
    ap.add_argument("--v7", default="renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl")
    ap.add_argument("--out", default="renders/v7_s2/stage2_train_v7_screened.jsonl")
    args = ap.parse_args()

    v6_rows = read_jsonl(Path(args.data))
    scores = {s["id"]: s for s in read_jsonl(ROOT / args.scores)}
    v7_rows = read_jsonl(ROOT / args.v7)
    kept, stats = screen(v6_rows, scores, bench_ids() | v7_ids(v7_rows))
    rows = kept + [{"messages": r["messages"]} for r in v7_rows]

    out = ROOT / args.out
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")

    steps = math.ceil(len(rows) / ROWS_PER_STEP)
    minutes = BOOT_MIN + STAGE1_MIN + steps * S2_SEC_PER_STEP / 60 + TAIL_MIN
    timeout = math.ceil(minutes * 1.15 / 5) * 5
    report = {
        "v6_rows_in": len(v6_rows),
        **dict(sorted(stats.items())),
        "v6_rows_kept": len(kept),
        "v7_rows": len(v7_rows),
        "stage2_rows": len(rows),
        "stage2_steps": steps,
        "est_minutes": round(minutes, 1),
        "est_cost_usd_h200": round(minutes / 60 * 5.0, 2),
        "timeout": f"{timeout}m",
        "max_cost_usd_h200": round(timeout / 60 * 5.0, 2),
        "out": str(out),
    }
    (out.parent / "build_report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
