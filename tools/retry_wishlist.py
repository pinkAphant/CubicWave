#!/usr/bin/env python3
"""4070S Error-Guided Diagnostic Repair Runner (`retry_wishlist.py`).

Instead of blind temperature=0.5 re-rolls, Attempt 1 samples cleanly (`temperature=0.2`), and Attempts 2..N
feed the exact `bpy` + `grpo_reward_v6` compiler failure diagnostics (`sc["reasons"]`) into the v6-trained
`REQUIRED GEOMETRIC ADJUSTMENTS` + `AFFIRMATIVE SAND3D PATTERNS` single-turn repair template.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import bench_v6_gguf_50 as bench  # noqa: E402
import kolmogorov_mini3d as m3d  # noqa: E402
import rescore_fixed as RF  # noqa: E402

OUT = ROOT / "renders" / "wishlist_retry"
OPENINGS = ("door", "window", "mirror", "gate", "hatch", "shutter", "porthole", "garage", "c12_", "tower", "butcher", "grocer")

POSITIVE_REPAIR_RULES = [
    "`s3d.at(part, z=z0)` seats the bottom base at `z0` (`z0..z0+h`), and `x, y` centers at `(x, y)` (`x+/-w/2`, `y+/-d/2`).",
    "Place perimeter piers, legs, and jambs inside target width `W` by centering at `x = +/-(W/2 - part_w/2)`.",
    "Place handles, knobs, and plates flush against the outer panel face at `y = y_host - d_host/2 - d_part/2`.",
    "Combine multi-material parts with `return s3d.assembly(id, *parts)` and group moving door/lid assemblies with `s3d.group(name, *parts)`.",
    "Create fresh dedicated cutter solids for `s3d.cut(host, cutter)` because `cut` and `join` consume tool arguments.",
    "Pass a 3D solid to `s3d.at(solid, x=..., y=..., z=...)`, and anchor joints on the stationary parent solid with `s3d.joint(name, moving, on=s3d.bbox(static_parent_solid, '+X-Z'), axis='Z', range=(0, 90))`.",
    "Carve linear channels, bowls, and openings with `s3d.cut(host, s3d.at(cutter_solid, ...))` or `s3d.shell(host, wall_t, open='+Z')`, and step adjacent surfaces by at least 4 mm so outer faces stay distinct.",
    "Give every primitive created in a loop an indexed unique name such as `f'picket_{i}'`.",
]


def _sanitize_positive(text: str) -> str:
    for pat, rep in (
        (r"\bdo not\b", "omit"),
        (r"\bdon't\b", "omit"),
        (r"\bnever\b", "always omit"),
        (r"\bcannot\b", "stays unable to"),
        (r"\bavoid\b", "prevent"),
    ):
        text = re.sub(pat, rep, text, flags=re.IGNORECASE)
    return text


def build_repair_prompt(tok, r: dict, reasons: list[str]) -> str:
    base_user = m3d.format_user_spec(
        r["id"],
        _sanitize_positive(r["prompt"]),
        dims_mm=r.get("dims_mm"),
        joints=r.get("joints") or [],
        tri_budget=r.get("tri_budget"),
    )
    clean_reasons = [_sanitize_positive(x) for x in (reasons or ["verify exact bounding box and 0mm part contact"])[:4]]
    diag_bullets = "\n".join(f"  * Resolve diagnostic: {d}" for d in clean_reasons)
    tips_bullets = "\n".join(f"  * {t}" for t in POSITIVE_REPAIR_RULES)
    user_rep = (
        f"{base_user}\n\n"
        f"REQUIRED GEOMETRIC ADJUSTMENTS:\n{diag_bullets}\n"
        f"AFFIRMATIVE SAND3D PATTERNS:\n{tips_bullets}"
    )
    msgs = [
        {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
        {"role": "user", "content": user_rep},
    ]
    try:
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True, enable_thinking=False)
    except TypeError:
        return tok.apply_chat_template(msgs, tokenize=False, add_generation_prompt=True)


def failing_ids(queue: dict[str, dict], only_new_pack: bool) -> list[str]:
    if only_new_pack:
        pack_p = ROOT / "docs" / "metropolis-work-orders" / "world_furnish_c12_pack.jsonl"
        if not pack_p.is_file():
            raise SystemExit("Run python tools/gen_world_furnish_c12_pack.py first.")
        return [
            json.loads(l)["id"]
            for l in pack_p.read_text(encoding="utf-8").splitlines()
            if l.strip()
        ]
    run = ROOT / "renders" / "wishlist_run"
    ran = {json.loads(l)["id"] for l in (run / "results.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()}
    fixed = run / "rescore" / "fixed_scores.jsonl"
    if not fixed.is_file():
        raise SystemExit("Run python tools/rescore_fixed.py first.")
    passed = {
        j["id"]
        for j in map(json.loads, fixed.read_text(encoding="utf-8").splitlines())
        if j["new"] >= 0.85 and not any("zfight" in x for x in (j.get("reasons") or []))
    }
    return sorted((ran - passed) & set(queue))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--server", default="http://127.0.0.1:8080")
    ap.add_argument("--tokenizer", default=str(bench.DEFAULT_TOKENIZER))
    ap.add_argument("--tries", type=int, default=3)
    ap.add_argument("--temperature", type=float, default=0.35)
    ap.add_argument("--seed", type=int, default=101)
    ap.add_argument("--accept", type=float, default=0.85)
    ap.add_argument("--max-tokens", type=int, default=1536)
    ap.add_argument("--timeout", type=float, default=300)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--only-openings", action="store_true")
    ap.add_argument("--skip-attempted", action="store_true", help="skip IDs already logged in attempts.jsonl")
    ap.add_argument("--world-furnish", action="store_true", help="run all items from world_furnish_c12_pack.jsonl locally on RTX 4070S")
    ap.add_argument("--python", default=RF.default_py())
    args = ap.parse_args()

    import hf_train_sand3d_v6_rlvr as trainer_mod
    from transformers import AutoTokenizer

    tok = AutoTokenizer.from_pretrained(args.tokenizer, trust_remote_code=True)
    worker, queue = RF.bpy_worker_source(), RF.load_queue()

    ids = failing_ids(queue, only_new_pack=args.world_furnish)
    is_open = lambda i: any(k in i for k in OPENINGS)  # noqa: E731
    ids = sorted(ids, key=lambda i: (not is_open(i), i))
    if args.only_openings:
        ids = [i for i in ids if is_open(i)]

    (OUT / "accepted").mkdir(parents=True, exist_ok=True)
    (OUT / "rescore").mkdir(exist_ok=True)
    att_p, fix_p = OUT / "attempts.jsonl", OUT / "rescore" / "fixed_scores.jsonl"
    won = {p.stem for p in (OUT / "accepted").glob("*.py")}
    seen_att = (
        {json.loads(l)["id"] for l in att_p.read_text(encoding="utf-8").splitlines() if l.strip()}
        if (args.skip_attempted and att_p.is_file())
        else set()
    )
    todo = [i for i in ids if i not in won and i not in seen_att]
    if args.limit:
        todo = todo[: args.limit]
    print(f"Running {len(todo)} items (diagnostic single-turn repair enabled, up to {args.tries} tries each)", flush=True)

    n_won = 0
    with att_p.open("a", encoding="utf-8") as fa, fix_p.open("a", encoding="utf-8") as ff:
        for n, i in enumerate(todo, 1):
            r = queue[i]
            ex = trainer_mod.format_grpo_example(tok, r)
            prev_reasons: list[str] = []
            last = None
            for t in range(args.tries):
                seed = args.seed + t
                prompt_str = ex["prompt"] if t == 0 else build_repair_prompt(tok, r, prev_reasons)
                temp = 0.2 if t == 0 else args.temperature
                t0 = time.time()
                try:
                    resp = bench._post(
                        f"{args.server}/completion",
                        {
                            "prompt": prompt_str,
                            "n_predict": args.max_tokens,
                            "temperature": temp,
                            "seed": seed,
                            "cache_prompt": False,
                        },
                        timeout=args.timeout,
                    )
                except Exception as e:
                    print(f"{i}: server error {e}", flush=True)
                    break
                text = resp.get("content", "")
                code = trainer_mod.extract_python_code(text)
                sc = RF.score_codes(worker, args.python, [(r, code)])[0]
                prev_reasons = sc.get("reasons") or []
                has_zf = any("zfight" in x for x in prev_reasons)
                last = (t + 1, sc["new"], has_zf)
                fa.write(
                    json.dumps(
                        {
                            "id": i,
                            "try": t + 1,
                            "mode": "initial" if t == 0 else "diagnostic_repair",
                            "seed": seed,
                            "reward": sc["new"],
                            "breakdown": sc["breakdown"],
                            "reasons": prev_reasons,
                            "gen_s": round(time.time() - t0, 1),
                        }
                    )
                    + "\n"
                )
                fa.flush()
                if sc["new"] >= args.accept and not has_zf:
                    n_won += 1
                    (OUT / "accepted" / f"{i}.py").write_text(code, encoding="utf-8")
                    ff.write(json.dumps({"id": i, **sc}) + "\n")
                    ff.flush()
                    break
            if last:
                print(
                    f"{n}/{len(todo)} {i}: try {last[0]} scored {last[1]:.3f} (zfight={last[2]}), rescued={n_won}",
                    flush=True,
                )


if __name__ == "__main__":
    main()
