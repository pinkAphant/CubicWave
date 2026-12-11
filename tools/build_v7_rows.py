#!/usr/bin/env python3
"""Build the v7 stage-2 SFT rows from every program that passes the FIXED v6 scorer (reward >= 0.85).

  python tools/build_v7_rows.py                      # wishlist_run only
  python tools/build_v7_rows.py --also renders/wishlist_retry   # plus 4070S retry accepts
  python tools/build_v7_rows.py --max-box-error 0.2   # drop rows whose build misses the target box by >20% on an axis

Reads <run>/rescore/fixed_scores.jsonl (one {"id","new",...} per accepted program, written by
tools/rescore_fixed.py) and <run>/accepted/<id>.py. Prompts come from the mega wishlist queue, in the
same user-message format as format_grpo_example. Held-out bench ids (renders/bench_v6) are excluded.
Writes renders/wishlist_run/rescore/v7_sft/stage2_train_wishlist_v7.jsonl and v7_keep_ids.txt.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUEUE = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"


def _system_prompt() -> str:
    src = (ROOT / "tools" / "hf_train_sand3d_v6_rlvr.py").read_text(encoding="utf-8")
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LORA_SFT_SYSTEM":
            return ast.literal_eval(n.value)
    raise SystemExit("LORA_SFT_SYSTEM not found")


def user_text(r: dict) -> str:
    lines = [f"Piece ID: `{r['id']}`"]
    if r.get("dims_mm"):
        lines.append(f"Target sorted bounding box (mm): {[round(float(x), 1) for x in r['dims_mm']]}")
    if r.get("joints"):
        lines.append(f"Required `s3d.joint` names: {r['joints']}")
    if r.get("tri_budget"):
        lines.append(f"Triangle budget: <= {int(r['tri_budget'])} triangles")
    lines.append(f"Specification: {r['prompt']}")
    return "\n".join(lines)


def box_error(j: dict) -> float:
    """Worst-axis relative miss of the built box vs the target box (0.0 when inside the scorer's tolerance)."""
    for r in j.get("reasons") or []:
        if r.startswith("world sorted extents"):
            got, want = (list(map(float, g.split(","))) for g in re.findall(r"\[([^\]]+)\]", r)[:2])
            return max(abs(a - b) / b for a, b in zip(got, want))
    return 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--also", action="append", default=[], help="extra run dir(s) with accepted/ + rescore/fixed_scores.jsonl")
    ap.add_argument("--accept", type=float, default=0.85)
    ap.add_argument("--max-box-error", type=float, default=None,
                    help="also drop rows whose built box misses the target box by more than this on any axis (0.2 = 20%%)")
    args = ap.parse_args()

    system = _system_prompt()
    queue = {json.loads(l)["id"]: json.loads(l) for l in QUEUE.read_text(encoding="utf-8").splitlines() if l.strip()}
    bench = set()
    for f in (ROOT / "renders" / "bench_v6").glob("*.jsonl"):
        bench |= {json.loads(l).get("id") for l in f.read_text(encoding="utf-8").splitlines() if l.strip()}

    picked: dict[str, Path] = {}
    for run in [ROOT / "renders" / "wishlist_run", *[ROOT / a for a in args.also]]:
        for l in (run / "rescore" / "fixed_scores.jsonl").read_text(encoding="utf-8").splitlines():
            j = json.loads(l)
            if args.max_box_error is not None and box_error(j) > args.max_box_error:
                continue
            if j["new"] >= args.accept and j["id"] not in bench and j["id"] not in picked:
                picked[j["id"]] = run / "accepted" / f"{j['id']}.py"

    out_dir = ROOT / "renders" / "wishlist_run" / "rescore" / "v7_sft"
    out_dir.mkdir(parents=True, exist_ok=True)
    ids = sorted(picked)
    with (out_dir / "stage2_train_wishlist_v7.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for i in ids:
            code = picked[i].read_text(encoding="utf-8").rstrip("\n")
            msgs = [{"role": "system", "content": system},
                    {"role": "user", "content": user_text(queue[i])},
                    {"role": "assistant", "content": f"```python\n{code}\n```"}]
            f.write(json.dumps({"messages": msgs}) + "\n")
    (out_dir.parent / "v7_keep_ids.txt").write_text("\n".join(ids) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(ids)} v7 rows -> {out_dir / 'stage2_train_wishlist_v7.jsonl'}")


if __name__ == "__main__":
    main()
