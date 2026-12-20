#!/usr/bin/env python3
"""Score every <run>/accepted/*.py with the strict v7 scorer (BVHTree connectivity + wafer + Z-fight gates + KHR export)."""
from __future__ import annotations

import argparse
import ast
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import grpo_reward_v6 as G  # noqa: E402

QUEUE = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"


def bpy_worker_source() -> str:
    src = (ROOT / "tools" / "hf_train_sand3d_v6_rlvr.py").read_text(encoding="utf-8")
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "_BPY_REWARD_SUBPROCESS":
            return ast.literal_eval(n.value)
    raise SystemExit("_BPY_REWARD_SUBPROCESS not found")


def default_py() -> str:
    env_py = os.environ.get("SAND3D_BPY_PYTHON", "").strip()
    if env_py:
        return env_py
    win = ROOT / ".venv-sand3d" / "Scripts" / "python.exe"
    nix = ROOT / ".venv-sand3d" / "bin" / "python"
    return str(win if win.is_file() else nix if nix.is_file() else sys.executable)


def spec_of(r: dict) -> dict:
    return {
        "prompt": r["prompt"],
        "dims_mm": r.get("dims_mm"),
        "joints": r.get("joints") or [],
        "tri_budget": r.get("tri_budget"),
        "ref_part_count": r.get("ref_part_count"),
        "ref_tris": r.get("ref_tris"),
        "ref_fill_ratio": r.get("ref_fill_ratio"),
    }


def score_codes(worker: str, py: str, items: list[tuple[dict, str]]) -> list[dict]:
    payload = [
        {"code": c, "dims_mm": r.get("dims_mm"), "joints": r.get("joints") or [], "prompt": r["prompt"]}
        for r, c in items
    ]
    with tempfile.TemporaryDirectory() as td:
        ip, op = Path(td) / "in.json", Path(td) / "out.json"
        ip.write_text(json.dumps(payload), encoding="utf-8")
        try:
            p = subprocess.run(
                [py, "-c", worker, str(ROOT / "sand3d"), str(ip), str(op)],
                capture_output=True,
                text=True,
                timeout=60 + 15 * len(items),
            )
            ok = p.returncode == 0 and op.is_file()
            ms = json.loads(op.read_text(encoding="utf-8")) if ok else None
            err = "" if ok else (p.stderr or p.stdout or "").strip()[-300:]
        except subprocess.TimeoutExpired:
            ms, err = None, "batch timeout"
    if ms is None:
        ms = [{"exec_ok": False, "problems": [f"scorer: {err}"]}] * len(items)
    out = []
    for (r, code), m in zip(items, ms):
        s = G.score_metrics_bundle(m, spec_of(r), code)
        out.append(
            {
                "new": s["reward"],
                "breakdown": s["breakdown"],
                "reasons": s["reasons"],
                "island_count": m.get("island_count"),
            }
        )
    return out


def load_queue(extra_queues: list[Path] | None = None) -> dict[str, dict]:
    paths = [QUEUE, *(extra_queues or [])]
    extra_pack = ROOT / "docs" / "metropolis-work-orders" / "world_furnish_c12_pack.jsonl"
    if extra_pack.is_file() and extra_pack not in paths:
        paths.append(extra_pack)
    merged: dict[str, dict] = {}
    for p in paths:
        if p.is_file():
            for l in p.read_text(encoding="utf-8").splitlines():
                if l.strip():
                    row = json.loads(l)
                    merged[row["id"]] = row
    return merged


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="renders/wishlist_run")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--batch", type=int, default=15)
    ap.add_argument("--python", default=default_py())
    args = ap.parse_args()

    run = ROOT / args.run
    worker, queue = bpy_worker_source(), load_queue()
    ids = [p.stem for p in sorted((run / "accepted").glob("*.py")) if p.stem in queue]
    batches = [ids[k : k + args.batch] for k in range(0, len(ids), args.batch)]

    def go(batch: list[str]) -> list[dict]:
        items = [(queue[i], (run / "accepted" / f"{i}.py").read_text(encoding="utf-8")) for i in batch]
        return [{"id": i, **s} for i, s in zip(batch, score_codes(worker, args.python, items))]

    (run / "rescore").mkdir(parents=True, exist_ok=True)
    n_pass = 0
    out_p = run / "rescore" / "fixed_scores.jsonl"
    with out_p.open("w", encoding="utf-8", newline="\n") as f, ThreadPoolExecutor(args.workers) as ex:
        for n, rows in enumerate(ex.map(go, batches), 1):
            for row in rows:
                has_zf = any("zfight" in r for r in (row.get("reasons") or []))
                n_pass += bool(row["new"] >= 0.85 and not has_zf)
                f.write(json.dumps(row) + "\n")
            print(f"{min(n * args.batch, len(ids))}/{len(ids)} scored, {n_pass} strict zero-zfight pass", flush=True)


if __name__ == "__main__":
    main()
