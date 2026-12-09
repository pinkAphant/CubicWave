#!/usr/bin/env python3
"""Paired 50-item held-out benchmark for merged sand3d v6 GGUFs served by llama-server.

Scores each completion with the SAME pieces Dr.GRPO trained against, so numbers are comparable:
  - prompt:  hf_train_sand3d_v6_rlvr.format_grpo_example() (system prompt + piece spec, rendered with the
             HF Qwen4 tokenizer chat template, enable_thinking=False) sent raw to llama-server /completion,
             so the GGUF's compatibility Jinja template is never used.
  - reward:  hf_train_sand3d_v6_rlvr.make_rlvr_reward_fn() -> headless bpy + sand3d==1.7.0 + grpo_reward_v6
             running in .venv-sand3d.

Greedy decoding (temperature 0, fixed seed) by default, so an SFT-only vs SFT+GRPO25 comparison is paired
per item rather than per sampling luck.

Usage (one server at a time on the 4070 Super):
  python tools/bench_v6_gguf_50.py --label sft-grpo25 --server http://127.0.0.1:8080
  python tools/bench_v6_gguf_50.py --label sft-only   --server http://127.0.0.1:8080
  python tools/bench_v6_gguf_50.py --compare renders/bench_v6/sft-only.jsonl renders/bench_v6/sft-grpo25.jsonl
"""

from __future__ import annotations

import argparse
import json
import statistics
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BATCH = Path(
    r"C:\Users\pifre\.gemini\antigravity\brain\622817e1-d848-4a6f-b313-0c2def6fcddd\scratch\supervised_50_batch.json"
)
# Tokenizer files are identical across base and merged dirs (the merger copies them verbatim).
DEFAULT_TOKENIZER = Path(r"D:\AI\models\Qwen4-35B-A3B")
OUT_DIR = ROOT / "renders" / "bench_v6"


def _post(url: str, payload: dict, timeout: float) -> dict:
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode("utf-8"), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read())


def score_with_breakdown(trainer_mod, grpo_mod, code: str, ex: dict) -> dict:
    """Same path as make_rlvr_reward_fn (bpy subprocess + score_metrics_bundle), but keeps the per-term
    breakdown, reasons and raw problems instead of only the scalar reward."""
    py = str(ROOT / ".venv-sand3d" / "Scripts" / "python.exe")
    metrics: dict = {"exec_ok": False, "problems": ["timeout"]}
    with tempfile.TemporaryDirectory() as td:
        ip, op = Path(td) / "in.json", Path(td) / "out.json"
        ip.write_text(json.dumps([{"code": code, "dims_mm": ex["dims_mm"], "joints": ex["joints"], "prompt": ex["raw_prompt_text"]}]), encoding="utf-8")
        try:
            p = subprocess.run([py, "-c", trainer_mod._BPY_REWARD_SUBPROCESS, str(ROOT / "tools"), str(ip), str(op)],
                               capture_output=True, text=True, timeout=25.0)
            if p.returncode == 0 and op.is_file():
                metrics = json.loads(op.read_text(encoding="utf-8"))[0]
            else:
                metrics = {"exec_ok": False, "problems": [(p.stderr or p.stdout or "").strip()[-400:]]}
        except subprocess.TimeoutExpired:
            pass
    spec = {"prompt": ex["raw_prompt_text"], "dims_mm": ex["dims_mm"], "joints": ex["joints"],
            "tri_budget": ex["tri_budget"], "ref_part_count": ex["ref_part_count"],
            "ref_tris": ex["ref_tris"], "ref_fill_ratio": ex["ref_fill_ratio"]}
    scored = grpo_mod.score_metrics_bundle(metrics, spec, code)
    return {
        "reward": float(scored["reward"]),
        "breakdown": scored.get("breakdown"),
        "reasons": scored.get("reasons"),
        "metrics": {k: v for k, v in metrics.items() if k != "traceback"},
    }


def run_bench(args: argparse.Namespace) -> None:
    sys.path.insert(0, str(ROOT / "tools"))
    import hf_train_sand3d_v6_rlvr as trainer_mod  # noqa: E402
    from transformers import AutoTokenizer  # noqa: E402

    items = json.loads(Path(args.batch).read_text(encoding="utf-8"))
    if args.limit:
        items = items[: args.limit]
    # Same loader as training (hf_train_sand3d_v6_rlvr.py L646): Qwen's own Qwen4ChatEncoder from the base repo.
    tok = AutoTokenizer.from_pretrained(str(args.tokenizer), trust_remote_code=True)
    grpo_mod = __import__("grpo_reward_v6")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_path = OUT_DIR / f"{args.label}.jsonl"
    done_ids: set[str] = set()
    if out_path.exists() and not args.fresh:
        done_ids = {json.loads(l)["id"] for l in out_path.read_text(encoding="utf-8").splitlines() if l.strip()}
    mode = "a" if done_ids else "w"

    with out_path.open(mode, encoding="utf-8") as fout:
        for i, r in enumerate(items, start=1):
            if r["id"] in done_ids:
                continue
            ex = trainer_mod.format_grpo_example(tok, r)
            t0 = time.time()
            resp = _post(
                f"{args.server}/completion",
                {
                    "prompt": ex["prompt"],
                    "n_predict": args.max_tokens,
                    "temperature": args.temperature,
                    "top_p": args.top_p,
                    "top_k": args.top_k,
                    "seed": args.seed,
                    "cache_prompt": False,
                },
                timeout=args.timeout,
            )
            gen_s = time.time() - t0
            text = resp.get("content", "")
            n_tok = int(resp.get("tokens_predicted", 0))
            truncated = bool(resp.get("truncated")) or resp.get("stop_type") == "limit"

            sc = score_with_breakdown(trainer_mod, grpo_mod, trainer_mod.extract_python_code(text), ex)
            reward = sc["reward"]

            row = {
                "id": r["id"],
                "bucket": r.get("bucket"),
                "category": r.get("category"),
                "reward": reward,
                "breakdown": sc["breakdown"],
                "reasons": sc["reasons"],
                "metrics": sc["metrics"],
                "tokens": n_tok,
                "hit_limit": truncated,
                "gen_s": round(gen_s, 2),
                "tok_per_s": round(n_tok / gen_s, 2) if gen_s > 0 else None,
                "completion": text,
            }
            fout.write(json.dumps(row) + "\n")
            fout.flush()
            print(
                f"[{args.label}] {i:02d}/{len(items)} {r['id']}: reward={reward:.3f} "
                f"tokens={n_tok} {row['tok_per_s']} tok/s{' LIMIT' if truncated else ''}",
                flush=True,
            )

    summarize(out_path)


def _load(path: Path) -> dict[str, dict]:
    return {
        (row := json.loads(l))["id"]: row for l in path.read_text(encoding="utf-8").splitlines() if l.strip()
    }


def summarize(path: Path) -> None:
    rows = list(_load(path).values())
    rewards = [r["reward"] for r in rows]
    zeros = sum(1 for x in rewards if x == 0.0)
    print(f"\n== {path.stem}: n={len(rows)} mean_reward={statistics.mean(rewards):.4f} "
          f"median={statistics.median(rewards):.4f} zero_reward={zeros} "
          f"hit_limit={sum(r['hit_limit'] for r in rows)}")
    buckets: dict[str, list[float]] = {}
    for r in rows:
        buckets.setdefault(str(r.get("bucket")), []).append(r["reward"])
    for b, xs in sorted(buckets.items()):
        print(f"   bucket={b}: n={len(xs)} mean={statistics.mean(xs):.4f} zero={sum(1 for x in xs if x == 0.0)}")


def compare(a_path: Path, b_path: Path) -> None:
    """Paired comparison: per-item deltas plus an exact sign-flip permutation p-value on the mean delta."""
    import random

    a, b = _load(a_path), _load(b_path)
    ids = sorted(set(a) & set(b))
    deltas = [b[i]["reward"] - a[i]["reward"] for i in ids]
    wins = sum(1 for d in deltas if d > 0)
    losses = sum(1 for d in deltas if d < 0)
    ties = len(deltas) - wins - losses
    mean_d = statistics.mean(deltas)

    rng = random.Random(0)
    n_perm = 20000
    extreme = 0
    for _ in range(n_perm):
        s = statistics.mean(d if rng.random() < 0.5 else -d for d in deltas)
        if abs(s) >= abs(mean_d) - 1e-12:
            extreme += 1
    p = (extreme + 1) / (n_perm + 1)

    summarize(a_path)
    summarize(b_path)
    print(f"\n== paired {b_path.stem} minus {a_path.stem} over {len(ids)} items: mean_delta={mean_d:+.4f} "
          f"wins={wins} losses={losses} ties={ties} two-sided sign-flip p={p:.4f}")
    flips = sorted(((b[i]["reward"] - a[i]["reward"], i) for i in ids), key=lambda t: t[0])
    print("   biggest regressions:", [(i, round(d, 3)) for d, i in flips[:5] if d < 0])
    print("   biggest gains:      ", [(i, round(d, 3)) for d, i in flips[::-1][:5] if d > 0])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--label")
    ap.add_argument("--server", default="http://127.0.0.1:8080")
    ap.add_argument("--batch", type=Path, default=DEFAULT_BATCH)
    ap.add_argument("--tokenizer", type=Path, default=DEFAULT_TOKENIZER)
    ap.add_argument("--max-tokens", type=int, default=1536)  # matches GRPO max_completion_length
    ap.add_argument("--temperature", type=float, default=0.0)
    ap.add_argument("--top-p", type=float, default=0.8)
    ap.add_argument("--top-k", type=int, default=20)
    ap.add_argument("--seed", type=int, default=1234)
    ap.add_argument("--timeout", type=float, default=900.0)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--fresh", action="store_true", help="Ignore existing results file instead of resuming")
    ap.add_argument("--compare", nargs=2, type=Path, metavar=("BASELINE_JSONL", "CANDIDATE_JSONL"))
    args = ap.parse_args()

    if args.compare:
        compare(*args.compare)
    elif args.label:
        run_bench(args)
    else:
        ap.error("pass --label to run, or --compare A B")


if __name__ == "__main__":
    main()
