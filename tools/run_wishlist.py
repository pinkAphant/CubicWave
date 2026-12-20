#!/usr/bin/env python3
"""Run the local v6 sft-only model (llama-server) over the mega wishlist, score every completion
with the training reward, and keep the good ones as new dataset rows. Resumable.

  python tools/run_wishlist.py --server http://127.0.0.1:8080 --limit 200
  python tools/run_wishlist.py --queue sand3d/catalog/world_catalog_v1_b01.jsonl --spec sft --out renders/world_catalog_run
--spec sft writes the user turn exactly as the v6 SFT data did (kolmogorov_mini3d.format_user_spec);
--spec grpo (default) keeps the RLVR prompt layout this script has always used.
Outputs (renders/wishlist_run/ or --out):
  results.jsonl        every item: reward, breakdown, reasons, tokens, completion
  accepted/<id>.py     programs with reward >= --accept (candidates for v7 SFT; run build_and_check before trusting)
Items already present in out_sand3d_hf/<id>.py are skipped. Order is a seeded shuffle so any prefix is representative.
"""
from __future__ import annotations

import argparse
import json
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import bench_v6_gguf_50 as bench  # noqa: E402

QUEUE = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"
OUT = ROOT / "renders" / "wishlist_run"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", default="http://127.0.0.1:8080")
    ap.add_argument("--tokenizer", default=str(bench.DEFAULT_TOKENIZER))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--queue", default=str(QUEUE), help="wishlist jsonl (default: mega_wishlist_queue.jsonl)")
    ap.add_argument("--accept", type=float, default=0.85)
    ap.add_argument("--max-tokens", type=int, default=1536)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--timeout", type=float, default=300)
    ap.add_argument("--spec", choices=["grpo", "sft"], default="grpo", help="user-turn layout sent to the model")
    ap.add_argument("--out", default=str(OUT), help="output dir (default: renders/wishlist_run)")
    args = ap.parse_args()
    out_dir = Path(args.out)

    import hf_train_sand3d_v6_rlvr as trainer_mod
    from transformers import AutoTokenizer

    grpo_mod = __import__("grpo_reward_v6")
    import kolmogorov_mini3d as m3d
    tok = AutoTokenizer.from_pretrained(args.tokenizer, trust_remote_code=True)

    items = [json.loads(l) for l in Path(args.queue).read_text(encoding="utf-8").splitlines() if l.strip()]
    built = {p.stem for p in (ROOT / "out_sand3d_hf").glob("*.py")}
    items = [r for r in items if r["id"] not in built]
    random.Random(args.seed).shuffle(items)

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "accepted").mkdir(exist_ok=True)
    res = out_dir / "results.jsonl"
    done = {json.loads(l)["id"] for l in res.read_text(encoding="utf-8").splitlines() if l.strip()} if res.exists() else set()
    todo = [r for r in items if r["id"] not in done]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(items)} candidates, {len(done)} done, running {len(todo)}", flush=True)

    n_ok = 0
    with res.open("a", encoding="utf-8") as f:
        for i, r in enumerate(todo, 1):
            ex = trainer_mod.format_grpo_example(tok, r)
            if args.spec == "sft":
                dims = r.get("dims_mm")
                u_txt = m3d.format_user_spec(r["id"], r["prompt"], dims_mm=sorted(dims) if dims else None,
                                             joints=r.get("joints") or [], tri_budget=r.get("tri_budget"))
                msgs = [{"role": "system", "content": trainer_mod.LORA_SFT_SYSTEM}, {"role": "user", "content": u_txt}]
                try:
                    ex["prompt"] = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True,
                                                           enable_thinking=False)
                except TypeError:
                    ex["prompt"] = tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)
            t0 = time.time()
            try:
                resp = bench._post(f"{args.server}/completion", {
                    "prompt": ex["prompt"], "n_predict": args.max_tokens, "temperature": args.temperature,
                    "seed": args.seed, "cache_prompt": False}, timeout=args.timeout)
            except Exception as e:  # server hiccup: log and move on
                print(f"{r['id']}: server error {e}", flush=True)
                continue
            text = resp.get("content", "")
            gen_s = time.time() - t0
            code = trainer_mod.extract_python_code(text)
            sc = bench.score_with_breakdown(trainer_mod, grpo_mod, code, ex)
            row = {"id": r["id"], "category": r.get("category"), "prompt": r["prompt"], "dims_mm": r.get("dims_mm"),
                   "joints": r.get("joints"), "reward": sc["reward"], "breakdown": sc["breakdown"],
                   "reasons": sc["reasons"], "tokens": resp.get("tokens_predicted"), "gen_s": round(gen_s, 1),
                   "completion": text}
            f.write(json.dumps(row) + "\n")
            f.flush()
            if sc["reward"] >= args.accept:
                n_ok += 1
                (out_dir / "accepted" / f"{r['id']}.py").write_text(code, encoding="utf-8")
            print(f"{i}/{len(todo)} {r['id']}: {sc['reward']:.3f} ({gen_s:.0f}s) accepted={n_ok}", flush=True)


if __name__ == "__main__":
    main()
