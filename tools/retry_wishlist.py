#!/usr/bin/env python3
"""4070S background job: re-roll every wishlist item that FAILS the fixed scorer, openings first.

The first wishlist pass ran at temperature 0 (one deterministic try per item). This gives each failed item
up to --tries sampled attempts (temperature 0.5, new seed each try) on the local v6 llama-server and keeps
the first one that scores >= --accept with the fixed scorer (KHR export gate on). Resumable: Ctrl+C any time.

  python -u tools/retry_wishlist.py --server http://127.0.0.1:8080
  python -u tools/retry_wishlist.py --only-openings          # doors, windows, mirrors, gates, hatches first and only

Order: openings (door/window/mirror/gate/hatch/shutter/porthole/garage) first, then everything else.
Outputs (renders/wishlist_retry/):
  attempts.jsonl            every attempt: id, try, seed, reward, breakdown, reasons, completion
  accepted/<id>.py          first passing program per item
  rescore/fixed_scores.jsonl  one row per accepted id, ready for tools/build_v7_rows.py --also renders/wishlist_retry
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import bench_v6_gguf_50 as bench  # noqa: E402
import rescore_fixed as RF  # noqa: E402

OUT = ROOT / "renders" / "wishlist_retry"
OPENINGS = ("door", "window", "mirror", "gate", "hatch", "shutter", "porthole", "garage")


def failing_ids() -> list[str]:
    """Every queue item the first pass ran that has no program passing the fixed scorer."""
    run = ROOT / "renders" / "wishlist_run"
    ran = {json.loads(l)["id"] for l in (run / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
    fixed = run / "rescore" / "fixed_scores.jsonl"
    if not fixed.is_file():
        raise SystemExit("run tools/rescore_fixed.py first (writes renders/wishlist_run/rescore/fixed_scores.jsonl)")
    passed = {j["id"] for j in map(json.loads, fixed.read_text(encoding="utf-8").splitlines()) if j["new"] >= 0.85}
    return sorted(ran - passed)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", default="http://127.0.0.1:8080")
    ap.add_argument("--tokenizer", default=str(bench.DEFAULT_TOKENIZER))
    ap.add_argument("--tries", type=int, default=4)
    ap.add_argument("--temperature", type=float, default=0.5)
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--accept", type=float, default=0.85)
    ap.add_argument("--max-tokens", type=int, default=1536)
    ap.add_argument("--timeout", type=float, default=300)
    ap.add_argument("--limit", type=int, default=0, help="stop after this many items")
    ap.add_argument("--only-openings", action="store_true")
    ap.add_argument("--python", default=RF.default_py())
    args = ap.parse_args()

    import hf_train_sand3d_v6_rlvr as trainer_mod
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(args.tokenizer, trust_remote_code=True)
    worker, queue = RF.bpy_worker_source(), RF.load_queue()

    ids = failing_ids()
    is_open = lambda i: any(k in i for k in OPENINGS)  # noqa: E731
    ids = sorted(ids, key=lambda i: (not is_open(i), i))
    if args.only_openings:
        ids = [i for i in ids if is_open(i)]

    (OUT / "accepted").mkdir(parents=True, exist_ok=True)
    (OUT / "rescore").mkdir(exist_ok=True)
    att_p, fix_p = OUT / "attempts.jsonl", OUT / "rescore" / "fixed_scores.jsonl"
    tries_done: dict[str, int] = {}
    if att_p.exists():
        for l in att_p.read_text(encoding="utf-8").splitlines():
            if l.strip():
                i = json.loads(l)["id"]
                tries_done[i] = tries_done.get(i, 0) + 1
    won = {p.stem for p in (OUT / "accepted").glob("*.py")}
    todo = [i for i in ids if i not in won and tries_done.get(i, 0) < args.tries]
    if args.limit:
        todo = todo[: args.limit]
    n_open = sum(is_open(i) for i in todo)
    print(f"{len(ids)} failing items ({sum(is_open(i) for i in ids)} openings); {len(won)} already rescued; "
          f"running {len(todo)} ({n_open} openings first), up to {args.tries} tries each", flush=True)

    n_won = 0
    with att_p.open("a", encoding="utf-8") as fa, fix_p.open("a", encoding="utf-8") as ff:
        for n, i in enumerate(todo, 1):
            r = queue[i]
            ex = trainer_mod.format_grpo_example(tok, r)
            last = None
            for t in range(tries_done.get(i, 0), args.tries):
                seed = args.seed + t
                t0 = time.time()
                try:
                    resp = bench._post(f"{args.server}/completion", {
                        "prompt": ex["prompt"], "n_predict": args.max_tokens, "temperature": args.temperature,
                        "seed": seed, "cache_prompt": False}, timeout=args.timeout)
                except Exception as e:  # server hiccup: log and move on
                    print(f"{i}: server error {e}", flush=True)
                    break
                text = resp.get("content", "")
                code = trainer_mod.extract_python_code(text)
                sc = RF.score_codes(worker, args.python, [(r, code)])[0]
                last = (t + 1, sc["new"])
                fa.write(json.dumps({"id": i, "try": t + 1, "seed": seed, "reward": sc["new"], "breakdown": sc["breakdown"],
                                     "reasons": sc["reasons"], "gen_s": round(time.time() - t0, 1), "completion": text}) + "\n")
                fa.flush()
                if sc["new"] >= args.accept:
                    n_won += 1
                    (OUT / "accepted" / f"{i}.py").write_text(code, encoding="utf-8")
                    ff.write(json.dumps({"id": i, **sc}) + "\n")
                    ff.flush()
                    break
            if last:
                print(f"{n}/{len(todo)} {i}: try {last[0]} scored {last[1]:.3f}, rescued={n_won}", flush=True)


if __name__ == "__main__":
    main()
