#!/usr/bin/env python3
"""Re-audit accepted sand3d programs for TRUE spatial-contact island count.

The old `renders/wishlist_run/island_audit.jsonl` counted raw glTF topological
vertex shells (unwelded sub-meshes), which reports e.g. 168 "islands" for a louver
whose slats all physically touch the frame. This tool runs the *same* worker as the
GRPO reward (`_BPY_REWARD_SUBPROCESS` in tools/hf_train_sand3d_v6_rlvr.py):
world AABB prefilter + BVH surface overlap + <=0.65 mm nearest-vertex contact +
joint parent/child links + union-find flood-fill.

Run with any Python that can spawn `.venv-sand3d` (the worker itself needs bpy):

    .venv-sand3d/Scripts/python.exe tools/audit_islands_v6.py
    .venv-sand3d/Scripts/python.exe tools/audit_islands_v6.py --smoke
    .venv-sand3d/Scripts/python.exe tools/audit_islands_v6.py --limit 20 --out renders/wishlist_run/island_audit.jsonl

The output JSONL is append-only and resumable: ids already present are skipped.
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRAINER = ROOT / "tools" / "hf_train_sand3d_v6_rlvr.py"
DEFAULT_DIR = ROOT / "renders" / "wishlist_run" / "accepted"
DEFAULT_OUT = ROOT / "renders" / "wishlist_run" / "island_audit.jsonl"

SMOKE_CASES = {
    # three exactly stacked boxes: one physical piece
    "smoke_connected_pillar": (
        "import sand3d as s3d\n"
        "def build():\n"
        "    a = s3d.at(s3d.material(s3d.box('base', 120, 120, 50), 'oak', '#8B5A2B'), z=0)\n"
        "    b = s3d.at(s3d.material(s3d.box('shaft', 80, 80, 50), 'oak', '#8B5A2B'), z=50)\n"
        "    c = s3d.at(s3d.material(s3d.box('cap', 100, 100, 50), 'brass', '#D4A843'), z=100)\n"
        "    return s3d.assembly('smoke_pillar', a, b, c)\n"
    ),
    # button 160 mm away from the base in X and Y: truly floating
    "smoke_floating_button": (
        "import sand3d as s3d\n"
        "def build():\n"
        "    base = s3d.at(s3d.material(s3d.box('base', 180, 180, 220), 'steel', '#C8323C'), z=0)\n"
        "    btn = s3d.at(s3d.material(s3d.box('floating_btn', 24, 24, 24), 'plastic', '#EEEEEE'), x=-160, y=-130, z=120)\n"
        "    return s3d.assembly('smoke_floating', base, btn)\n"
    ),
}


def load_worker_source() -> str:
    """Extract the `_BPY_REWARD_SUBPROCESS` string literal without importing torch/transformers."""
    tree = ast.parse(TRAINER.read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for tgt in node.targets:
                if isinstance(tgt, ast.Name) and tgt.id == "_BPY_REWARD_SUBPROCESS":
                    return ast.literal_eval(node.value)
    raise SystemExit(f"could not find _BPY_REWARD_SUBPROCESS in {TRAINER}")


def bpy_python() -> str:
    env_py = os.environ.get("SAND3D_BPY_PYTHON", "").strip()
    if env_py:
        return env_py
    win = ROOT / ".venv-sand3d" / "Scripts" / "python.exe"
    nix = ROOT / ".venv-sand3d" / "bin" / "python"
    for cand in (win, nix):
        if cand.is_file():
            return str(cand)
    return sys.executable


def worker_env() -> dict[str, str]:
    env = dict(os.environ)
    parts = [str(ROOT), str(ROOT / "sand3d"), str(ROOT / "tools"), str(ROOT / "sand3d" / "programs")]
    prev = env.get("PYTHONPATH", "")
    env["PYTHONPATH"] = os.pathsep.join(parts + ([prev] if prev else []))
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def run_batch(worker: str, items: list[dict], timeout: float) -> list[dict]:
    """Run the exact reward worker on a batch; returns one metrics dict per item."""
    os.environ.setdefault("SAND3D_NO_PREVIEW", "1")
    with tempfile.TemporaryDirectory() as td_s:
        td = Path(td_s)
        in_p = td / "in.json"
        out_p = td / "out.json"
        in_p.write_text(json.dumps(items), encoding="utf-8")
        proc = subprocess.run(
            [bpy_python(), "-c", worker, str(ROOT / "tools"), str(in_p), str(out_p)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            timeout=timeout,
            env=worker_env(),
            encoding="utf-8",
            errors="replace",
        )
        if proc.returncode != 0 or not out_p.is_file():
            tail = ((proc.stderr or "") + (proc.stdout or "")).strip()[-500:]
            raise RuntimeError(f"worker rc={proc.returncode}: {tail}")
        rows = json.loads(out_p.read_text(encoding="utf-8"))
    if len(rows) != len(items):
        raise RuntimeError(f"worker returned {len(rows)} rows for {len(items)} items")
    return rows


def record(item_id: str, metrics: dict) -> dict:
    problems = [str(p) for p in (metrics.get("problems") or [])]
    return {
        "id": item_id,
        "island_count": metrics.get("island_count"),
        "exec_ok": bool(metrics.get("exec_ok")),
        "floating": any("disconnected floating" in p for p in problems),
        "disconnected_assembly": any("disconnected assembly" in p for p in problems),
        "problems": problems,
    }


def smoke(worker: str) -> int:
    items = [{"code": code, "dims_mm": None, "joints": [], "prompt": ""} for code in SMOKE_CASES.values()]
    rows = run_batch(worker, items, timeout=180)
    ids = list(SMOKE_CASES)
    ok = True
    for i, metrics in enumerate(rows):
        n = metrics.get("island_count")
        print(f"[smoke] {ids[i]}: exec_ok={metrics.get('exec_ok')} island_count={n} problems={metrics.get('problems')}")
        if ids[i] == "smoke_connected_pillar" and n != 1:
            ok = False
        if ids[i] == "smoke_floating_button" and (n is None or n < 2):
            ok = False
    print("[smoke] PASS" if ok else "[smoke] FAIL")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--dir", type=Path, default=DEFAULT_DIR, help="directory of accepted .py programs")
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT, help="output JSONL (append-only, resumable)")
    ap.add_argument("--batch", type=int, default=40, help="items per bpy subprocess")
    ap.add_argument("--limit", type=int, default=0, help="only the first N pending items (0 = all)")
    ap.add_argument("--smoke", action="store_true", help="run connected/floating fixtures and exit")
    args = ap.parse_args()

    worker = load_worker_source()
    if args.smoke:
        return smoke(worker)

    progs = sorted(args.dir.glob("*.py"))
    if not progs:
        print(f"no .py programs in {args.dir}", file=sys.stderr)
        return 1

    done: set[str] = set()
    if args.out.is_file():
        for line in args.out.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    done.add(json.loads(line)["id"])
                except Exception:
                    pass
    pending = [p for p in progs if p.stem not in done]
    if args.limit:
        pending = pending[: args.limit]
    print(
        f"[audit] {len(progs)} programs | {len(done)} already audited | {len(pending)} pending | out={args.out}",
        flush=True,
    )
    if not pending:
        return 0

    args.out.parent.mkdir(parents=True, exist_ok=True)
    errors = 0
    with args.out.open("a", encoding="utf-8") as fh:
        for start in range(0, len(pending), args.batch):
            chunk = pending[start : start + args.batch]
            items = [{"code": p.read_text(encoding="utf-8"), "dims_mm": None, "joints": [], "prompt": ""} for p in chunk]
            try:
                rows = run_batch(worker, items, timeout=max(120.0, 12.0 * len(chunk)))
            except Exception as exc:
                # Isolate a crashing program instead of losing the whole batch.
                print(f"[audit] batch {start}..{start + len(chunk)} failed ({exc}); retrying singly", flush=True)
                rows = []
                for p, it in zip(chunk, items):
                    try:
                        rows.append(run_batch(worker, [it], timeout=120.0)[0])
                    except Exception as exc_one:
                        errors += 1
                        print(f"[audit] {p.stem}: worker error {exc_one}", flush=True)
                        rows.append({"exec_ok": False, "island_count": None, "problems": [f"worker_error: {exc_one}"]})
            for p, metrics in zip(chunk, rows):
                fh.write(json.dumps(record(p.stem, metrics)) + "\n")
            fh.flush()
            print(f"[audit] {min(start + len(chunk), len(pending))}/{len(pending)}", flush=True)

    rows = []
    for line in args.out.read_text(encoding="utf-8").splitlines():
        if line.strip():
            try:
                rows.append(json.loads(line))
            except Exception:
                pass
    one = sum(1 for r in rows if r.get("island_count") == 1)
    multi = sum(1 for r in rows if isinstance(r.get("island_count"), int) and r["island_count"] > 1)
    unknown = len(rows) - one - multi
    print(
        f"[audit] TOTAL audited={len(rows)} | 1 island (connected)={one} | "
        f">1 island (floating/multi)={multi} | unknown={unknown} | worker_errors={errors}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
