#!/usr/bin/env python3
"""Drop-in CubicWave v7 Clean-Up & Repair Patcher (`apply_v7_clean_patch.py`).

Run from the root of `D:\\CubicWave`:
    python tools/apply_v7_clean_patch.py

What this script fixes in one idempotent pass (works on `main` or after merging `v7-data-and-4070s-retry`):
1. Restores `"zfight"` to `has_phys_err` in `tools/grpo_reward_v6.py` so coplanar mesh flicker scores 0.0 on
   Stage 3 instead of 0.22 (blocking the 623 Z-fighting completions from entering v7 SFT).
2. Ensures `tools/hf_train_sand3d_v6_rlvr.py` returns `(out, island_count)` from `_geom_problems`, matching
   `main` commit `0a9c32b`.
3. Installs clean `tools/rescore_fixed.py` and tightened `tools/build_v7_rows.py`:
   - Enforces zero `"zfight"` (`--allow-zfight` off by default) and `--max-box-error 0.05` (5% max bbox miss).
   - Emits paired user prompts in BOTH `kolmogorov_mini3d.format_user_spec` and `format_grpo_example` formats
     so v7 stays calibrated across Studio UI (`:3141`), `build_v6_dataset.py`, and `run_wishlist.py`.
   - Automatically includes the 3 top-level v7 opening reference programs (studio + batch + terse).
4. Installs error-guided `tools/retry_wishlist.py`:
   - Attempt 1 samples cleanly (`temperature=0.2`).
   - Attempts 2..N feed the previous attempt's exact compiler `reasons` into the v6-trained
     `REQUIRED GEOMETRIC ADJUSTMENTS` + `AFFIRMATIVE SAND3D PATTERNS` single-turn repair template.
5. Writes X-centered (`x = 0`), zero-Z-fight top-level reference opening programs into `sand3d/programs/`:
   - `door_interior_36x80_in_wall.py` (adds 3 physical brass hinge knuckles bridging the 2 mm hinge gap)
   - `window_fixed_3050_vinyl.py` (centered at `x = -451..451`)
   - `mirror_wall_poplar_21x36.py` (centered at `x = -267..267`, 534 x 33 x 914 mm)
   and fixes the quoted `sys.path.insert` bug in `sand3d/programs/v7_openings/boxcheck.py` if present.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import json
import re
from pathlib import Path


def resolve_root() -> Path:
    here = Path(__file__).resolve()
    if (here.parent / "sand3d").is_dir() and (here.parent / "tools").is_dir():
        return here.parent
    if (here.parent.parent / "sand3d").is_dir() and (here.parent.parent / "tools").is_dir():
        return here.parent.parent
    cwd = Path.cwd().resolve()
    if (cwd / "sand3d").is_dir() and (cwd / "tools").is_dir():
        return cwd
    raise SystemExit("Run apply_v7_clean_patch.py from D:\\CubicWave (or D:\\CubicWave\\tools).")


DOOR_PROGRAM = """\
\"\"\"Interior 36 x 80 in prehung door with three brass hinge knuckles in a cut wall rough opening.

Piece ID: `door_interior_36x80_in_wall`
Target bounding-box extents (sorted mm): 150 x 1830 x 2438 mm (floor seated at z = 0)
Required named joints (`s3d.joint`): leaf_hinge
\"\"\"
import sand3d as s3d

PINE = ("pine", "#EFE9DD")
LEAF = ("pine", "#F4F1EA")
WALL = ("concrete", "#E6E2DA")
BRASS = ("brass", "#C9A24B")

PIECE_META = {"colliderMode": "trimesh"}


def _box_corners(name: str, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, mat=PINE):
    ob = s3d.box(name, x1 - x0, y1 - y0, z1 - z0)
    s3d.at(ob, x=x0, y=y0, z=z0, anchor="-X-Y-Z")
    return s3d.material(ob, *mat)


def build():
    wall = _box_corners("wall_panel", -915, -58, 0, 915, 58, 2438, WALL)
    ro = s3d.box("wall_rough_opening_cut", 966, 156, 2116)
    s3d.at(ro, x=-483, y=-78, z=-20, anchor="-X-Y-Z")
    wall = s3d.cut(wall, ro)

    jamb_hinge = _box_corners("jamb_hinge", -483, -58, 0, -459, 58, 2057)
    jamb_latch = _box_corners("jamb_latch", 460, -58, 0, 483, 58, 2057)
    lintel = _box_corners("lintel_head_jamb", -483, -58, 2057, 483, 58, 2096)

    # Door stops stepped 4 mm inside jamb rabbet so stop and casing faces stay distinct
    stop_hinge = _box_corners("jamb_stop_hinge", -459, -9, 0, -447, 23, 2045)
    stop_latch = _box_corners("jamb_stop_latch", 448, -9, 0, 460, 23, 2045)
    stop_head = _box_corners("lintel_stop", -459, -9, 2045, 460, 23, 2057)

    casing = []
    for side, (y0, y1) in (("front", (58, 75)), ("back", (-75, -58))):
        casing.append(_box_corners(f"casing_{side}_hinge", -520, y0, 0, -463, y1, 2057))
        casing.append(_box_corners(f"casing_{side}_latch", 464, y0, 0, 521, y1, 2057))
        casing.append(_box_corners(f"casing_{side}_head", -520, y0, 2057, 521, y1, 2114))

    # Three physical brass hinge barrels bridge jamb_hinge (x=-459) across the 2 mm gap to door_leaf (x=-457)
    knuckles_static = []
    for idx, hz in enumerate((280, 1020, 1760)):
        kn = s3d.material(s3d.cylinder(f"hinge_barrel_jamb_{idx}", 14, 48), *BRASS)
        knuckles_static.append(s3d.at(kn, x=-458, y=58, z=hz))

    leaf_panel = _box_corners("door_leaf_panel", -457, 23, 22, 457, 58, 2054, LEAF)
    handle_front = _box_corners("door_lever_front", 370, 58, 980, 435, 76, 1002, BRASS)
    handle_back = _box_corners("door_lever_back", 370, 5, 980, 435, 23, 1002, BRASS)
    leaf_knuckles = []
    for idx, hz in enumerate((328, 1068, 1808)):
        lkn = s3d.material(s3d.cylinder(f"hinge_barrel_leaf_{idx}", 14, 42), *BRASS)
        leaf_knuckles.append(s3d.at(lkn, x=-458, y=58, z=hz))

    leaf = s3d.group("door_leaf", leaf_panel, handle_front, handle_back, *leaf_knuckles)
    s3d.joint("leaf_hinge", leaf, on=s3d.bbox(jamb_hinge, "+X+Y-Z"), kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly(
        "door_interior_36x80_in_wall",
        wall,
        jamb_hinge,
        jamb_latch,
        lintel,
        stop_hinge,
        stop_latch,
        stop_head,
        *casing,
        *knuckles_static,
        leaf,
    )
"""

WINDOW_PROGRAM = """\
\"\"\"Fixed vinyl picture window (3-0/5-0), centered at X=0, Y=0, seated at Z=0.

Piece ID: `window_fixed_3050_vinyl`
Target bounding-box extents (sorted mm): 68 x 902 x 1511 mm (floor seated at z = 0)
Articulation: static rigid assembly
\"\"\"
import sand3d as s3d

VINYL = ("plastic", "#F3F3EF")
GLASS = ("glass", "#BFE3EE")


def build():
    frame = s3d.material(s3d.box("window_frame", 902, 68, 1511), *VINYL)
    s3d.at(frame, x=-451, y=-34, z=0, anchor="-X-Y-Z")

    sight = s3d.box("window_sight_cut", 826, 108, 1435)
    s3d.at(sight, x=-413, y=-54, z=38, anchor="-X-Y-Z")

    pocket = s3d.box("window_glass_pocket_cut", 850, 39, 1460)
    s3d.at(pocket, x=-425, y=-54, z=25, anchor="-X-Y-Z")
    frame = s3d.cut(frame, sight, pocket)

    # Inset IGU 4 mm behind exterior face (-30..-15) so exterior plane has zero coplanar Z-fight
    igu = s3d.material(s3d.box("window_igu", 850, 15, 1460), *GLASS, opacity=0.35)
    s3d.at(igu, x=-425, y=-30, z=25, anchor="-X-Y-Z")

    return s3d.assembly("window_fixed_3050_vinyl", frame, igu)
"""

MIRROR_PROGRAM = """\
\"\"\"Framed poplar wall mirror (534 x 33 x 914 mm), centered at X=0 with rabbeted mirror and plywood backer.

Piece ID: `mirror_wall_poplar_21x36`
Target bounding-box extents (sorted mm): 33 x 534 x 914 mm (floor seated at z = 0)
Articulation: static rigid assembly
\"\"\"
import sand3d as s3d

POPLAR = ("birch", "#E9E1CF")
MIRROR = ("chrome", "#D6DBE0")
PLY = ("birch", "#C9A97A")


def _part(name: str, x0: int, y0: int, z0: int, x1: int, y1: int, z1: int, mat):
    ob = s3d.box(name, x1 - x0, y1 - y0, z1 - z0)
    s3d.at(ob, x=x0, y=y0, z=z0, anchor="-X-Y-Z")
    return s3d.material(ob, *mat)


def build():
    frame = _part("mirror_frame", -267, -16, 0, 267, 3, 914, POPLAR)
    sight = s3d.box("mirror_sight_cut", 382, 59, 762)
    s3d.at(sight, x=-191, y=-36, z=76, anchor="-X-Y-Z")

    rabbet = s3d.box("mirror_rabbet_cut", 394, 26, 774)
    s3d.at(rabbet, x=-197, y=-3, z=70, anchor="-X-Y-Z")
    frame = s3d.cut(frame, sight, rabbet)

    glass = _part("mirror_glass", -197, -3, 70, 197, 7, 844, MIRROR)
    backer = _part("mirror_backer", -216, 7, 51, 216, 17, 863, PLY)

    return s3d.assembly("mirror_wall_poplar_21x36", frame, glass, backer)
"""

RESCORE_FIXED_CODE = """\
#!/usr/bin/env python3
\"\"\"Score every <run>/accepted/*.py with the strict v7 scorer (BVHTree connectivity + wafer + Z-fight gates + KHR export).\"\"\"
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
    with out_p.open("w", encoding="utf-8", newline="\\n") as f, ThreadPoolExecutor(args.workers) as ex:
        for n, rows in enumerate(ex.map(go, batches), 1):
            for row in rows:
                has_zf = any("zfight" in r for r in (row.get("reasons") or []))
                n_pass += bool(row["new"] >= 0.85 and not has_zf)
                f.write(json.dumps(row) + "\\n")
            print(f"{min(n * args.batch, len(ids))}/{len(ids)} scored, {n_pass} strict zero-zfight pass", flush=True)


if __name__ == "__main__":
    main()
"""

BUILD_V7_ROWS_CODE = """\
#!/usr/bin/env python3
\"\"\"Build clean, zero-Z-fight v7 Stage-2 SFT rows in BOTH studio (`format_user_spec`) and batch (`format_grpo_example`) templates.

  python tools/build_v7_rows.py
  python tools/build_v7_rows.py --also renders/wishlist_retry --max-box-error 0.05
\"\"\"
from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import kolmogorov_mini3d as m3d  # noqa: E402
import rescore_fixed as RF  # noqa: E402

OPENING_REFS = [
    {
        "id": "door_interior_36x80_in_wall",
        "prompt": "Interior 36 x 80 in prehung pine door on 19 mm jambs with three brass hinge knuckles, stops, front/back colonial casing, and lever handles set inside a 1830 x 116 x 2438 mm concrete wall panel with a through-cut rough opening.",
        "dims_mm": [150.0, 1830.0, 2438.0],
        "joints": ["leaf_hinge"],
        "tri_budget": 420,
    },
    {
        "id": "window_fixed_3050_vinyl",
        "prompt": "Fixed 902 x 68 x 1511 mm vinyl picture window centered at X=0, Y=0 and seated at Z=0 with a through-cut 826 x 1435 mm sight opening, exterior glazing pocket, and 15 mm translucent glass IGU.",
        "dims_mm": [68.0, 902.0, 1511.0],
        "joints": [],
        "tri_budget": 180,
    },
    {
        "id": "mirror_wall_poplar_21x36",
        "prompt": "Framed 534 x 33 x 914 mm poplar wall mirror centered at X=0 and seated at Z=0 with a 76 mm sight border cut through, rear rabbet pocket, 10 mm chrome mirror pane, and 10 mm birch plywood backer.",
        "dims_mm": [33.0, 534.0, 914.0],
        "joints": [],
        "tri_budget": 180,
    },
]

BANNED_NEG_RE = re.compile(r"\\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\\b", re.I)


def sanitize_affirmative(text: str) -> str:
    repls = [
        (r"\\bdo not\\b", "omit"),
        (r"\\bdon't\\b", "omit"),
        (r"\\bnever\\b", "always omit"),
        (r"\\bcannot\\b", "stays unable to"),
        (r"\\bcan't\\b", "stays unable to"),
        (r"\\bavoid\\b", "prevent"),
        (r"\\bprohibited\\b", "excluded"),
        (r"\\bforbidden\\b", "excluded"),
    ]
    out = text
    for pat, rep in repls:
        out = re.sub(pat, rep, out, flags=re.IGNORECASE)
    return out


def _system_prompt() -> str:
    src = (ROOT / "tools" / "hf_train_sand3d_v6_rlvr.py").read_text(encoding="utf-8")
    for n in ast.parse(src).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", "") == "LORA_SFT_SYSTEM":
            return ast.literal_eval(n.value)
    return m3d.LORA_SFT_SYSTEM


def user_text_batch(r: dict) -> str:
    lines = [f"Piece ID: `{r['id']}`"]
    if r.get("dims_mm"):
        lines.append(f"Target sorted bounding box (mm): {[round(float(x), 1) for x in r['dims_mm']]}")
    if r.get("joints"):
        lines.append(f"Required `s3d.joint` names: {r['joints']}")
    if r.get("tri_budget"):
        lines.append(f"Triangle budget: <= {int(r['tri_budget'])} triangles")
    lines.append(f"Specification: {sanitize_affirmative(r['prompt'])}")
    return "\\n".join(lines)


def user_text_studio(r: dict) -> str:
    return m3d.format_user_spec(
        r["id"],
        sanitize_affirmative(r["prompt"]),
        dims_mm=r.get("dims_mm"),
        joints=r.get("joints") or [],
        tri_budget=r.get("tri_budget"),
    )


def box_error(j: dict) -> float:
    for r in j.get("reasons") or []:
        if r.startswith("world sorted extents"):
            got, want = (list(map(float, g.split(","))) for g in re.findall(r"\\[([^\\]]+)\\]", r)[:2])
            return max(abs(a - b) / max(b, 1.0) for a, b in zip(got, want))
    return 0.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--also", action="append", default=[], help="extra run dir(s) with accepted/ + rescore/fixed_scores.jsonl")
    ap.add_argument("--accept", type=float, default=0.85)
    ap.add_argument("--max-box-error", type=float, default=0.05, help="max relative axis bbox miss (default 0.05 = 5%%)")
    ap.add_argument("--allow-zfight", action="store_true", help="keep rows with coplanar zfight warnings (default: False)")
    ap.add_argument("--single-template", action="store_true", help="emit only batch format instead of paired studio+batch templates")
    args = ap.parse_args()

    system = _system_prompt()
    queue = RF.load_queue()
    bench = set()
    bench_dir = ROOT / "renders" / "bench_v6"
    if bench_dir.is_dir():
        for f in bench_dir.glob("*.jsonl"):
            bench |= {json.loads(l).get("id") for l in f.read_text(encoding="utf-8").splitlines() if l.strip()}

    picked: dict[str, Path] = {}
    stats = {"total_seen": 0, "dropped_zfight": 0, "dropped_bbox": 0, "dropped_low_score": 0}

    for run in [ROOT / "renders" / "wishlist_run", *[ROOT / a for a in args.also]]:
        fs_path = run / "rescore" / "fixed_scores.jsonl"
        if not fs_path.is_file():
            continue
        for l in fs_path.read_text(encoding="utf-8").splitlines():
            if not l.strip():
                continue
            j = json.loads(l)
            stats["total_seen"] += 1
            reasons = j.get("reasons") or []
            if not args.allow_zfight and any("zfight" in r for r in reasons):
                stats["dropped_zfight"] += 1
                continue
            if args.max_box_error is not None and box_error(j) > args.max_box_error:
                stats["dropped_bbox"] += 1
                continue
            if j["new"] < args.accept:
                stats["dropped_low_score"] += 1
                continue
            pid = j["id"]
            cand_py = run / "accepted" / f"{pid}.py"
            if pid not in bench and pid in queue and pid not in picked and cand_py.is_file():
                picked[pid] = cand_py

    out_dir = ROOT / "renders" / "wishlist_run" / "rescore" / "v7_sft"
    out_dir.mkdir(parents=True, exist_ok=True)
    rows_out: list[dict] = []

    for pid in sorted(picked):
        code = picked[pid].read_text(encoding="utf-8").rstrip("\\n")
        q_row = queue[pid]
        rows_out.append(
            {
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_text_batch(q_row)},
                    {"role": "assistant", "content": f"```python\\n{code}\\n```"},
                ]
            }
        )
        if not args.single_template:
            rows_out.append(
                {
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": user_text_studio(q_row)},
                        {"role": "assistant", "content": f"```python\\n{code}\\n```"},
                    ]
                }
            )

    openings_added = 0
    for oref in OPENING_REFS:
        op_path = ROOT / "sand3d" / "programs" / f"{oref['id']}.py"
        if op_path.is_file() and oref["id"] not in bench:
            ocode = op_path.read_text(encoding="utf-8").rstrip("\\n")
            for u_txt in (
                user_text_batch(oref),
                user_text_studio(oref),
                m3d.format_user_spec(oref["id"], oref["id"].replace("_", " "), dims_mm=None, joints=oref["joints"]),
            ):
                rows_out.append(
                    {
                        "messages": [
                            {"role": "system", "content": system},
                            {"role": "user", "content": u_txt},
                            {"role": "assistant", "content": f"```python\\n{ocode}\\n```"},
                        ]
                    }
                )
            openings_added += 1

    for idx, row in enumerate(rows_out):
        m = BANNED_NEG_RE.search(row["messages"][1]["content"])
        if m:
            raise AssertionError(f"Negative phrasing {m.group(0)!r} in row {idx}")

    out_jsonl = out_dir / "stage2_train_wishlist_v7.jsonl"
    with out_jsonl.open("w", encoding="utf-8", newline="\\n") as f:
        for row in rows_out:
            f.write(json.dumps(row) + "\\n")

    keep_file = out_dir.parent / "v7_keep_ids.txt"
    keep_file.write_text("\\n".join(sorted(picked)) + "\\n", encoding="utf-8", newline="\\n")
    print(
        json.dumps(
            {
                **stats,
                "clean_unique_wishlist_programs": len(picked),
                "opening_reference_programs": openings_added,
                "total_v7_extra_s2_rows": len(rows_out),
                "out_jsonl": str(out_jsonl),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
"""

RETRY_WISHLIST_CODE = """\
#!/usr/bin/env python3
\"\"\"4070S Error-Guided Diagnostic Repair Runner (`retry_wishlist.py`).

Instead of blind temperature=0.5 re-rolls, Attempt 1 samples cleanly (`temperature=0.2`), and Attempts 2..N
feed the exact `bpy` + `grpo_reward_v6` compiler failure diagnostics (`sc["reasons"]`) into the v6-trained
`REQUIRED GEOMETRIC ADJUSTMENTS` + `AFFIRMATIVE SAND3D PATTERNS` single-turn repair template.
\"\"\"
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
        (r"\\bdo not\\b", "omit"),
        (r"\\bdon't\\b", "omit"),
        (r"\\bnever\\b", "always omit"),
        (r"\\bcannot\\b", "stays unable to"),
        (r"\\bavoid\\b", "prevent"),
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
    diag_bullets = "\\n".join(f"  * Resolve diagnostic: {d}" for d in clean_reasons)
    tips_bullets = "\\n".join(f"  * {t}" for t in POSITIVE_REPAIR_RULES)
    user_rep = (
        f"{base_user}\\n\\n"
        f"REQUIRED GEOMETRIC ADJUSTMENTS:\\n{diag_bullets}\\n"
        f"AFFIRMATIVE SAND3D PATTERNS:\\n{tips_bullets}"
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
            if l.strip() and json.loads(l).get("tier") != "kimi-hero"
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
    ap.add_argument("--world-furnish", action="store_true", help="run all 4070s-tier items from world_furnish_c12_pack.jsonl")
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
    todo = [i for i in ids if i not in won]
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
                    + "\\n"
                )
                fa.flush()
                if sc["new"] >= args.accept and not has_zf:
                    n_won += 1
                    (OUT / "accepted" / f"{i}.py").write_text(code, encoding="utf-8")
                    ff.write(json.dumps({"id": i, **sc}) + "\\n")
                    ff.flush()
                    break
            if last:
                print(
                    f"{n}/{len(todo)} {i}: try {last[0]} scored {last[1]:.3f} (zfight={last[2]}), rescued={n_won}",
                    flush=True,
                )


if __name__ == "__main__":
    main()
"""


def patch_grpo_reward(root: Path) -> str:
    p = root / "tools" / "grpo_reward_v6.py"
    src = p.read_text(encoding="utf-8")
    old_block = (
        '    has_phys_err = any(\n'
        '        any(tok in p for tok in ("floating island", "disconnected", "wafer"))\n'
        '        for p in reasons\n'
        '    ) or solid_brick\n'
        '    # Z-fight is a cosmetic flicker (flush leg/apron faces), not a broken object: small penalty only,\n'
        '    # so it never zeroes connectivity or cuts structural fidelity. Rendered audit: renders/wishlist_run/rescore/.\n'
        '    has_zfight = any("zfight" in p for p in reasons)\n'
        '    if not has_phys_err:\n'
        '        breakdown["s3_connectivity_and_zfight"] = 0.22 if has_zfight else 0.25'
    )
    new_block = (
        '    has_phys_err = any(\n'
        '        any(tok in p for tok in ("floating island", "disconnected", "zfight", "wafer"))\n'
        '        for p in reasons\n'
        '    ) or solid_brick\n'
        '    if not has_phys_err:\n'
        '        breakdown["s3_connectivity_and_zfight"] = 0.25'
    )
    if old_block in src:
        p.write_text(src.replace(old_block, new_block, 1), encoding="utf-8", newline="\n")
        return "restored strict zfight Stage-3 gate (0.0 on coplanar flicker)"
    if '"floating island", "disconnected", "zfight", "wafer"' in src:
        return "already enforces strict zfight Stage-3 gate"
    raise RuntimeError("Unexpected Stage-3 block in tools/grpo_reward_v6.py; inspect lines 250-265.")


def patch_trainer_tuple_return(root: Path) -> str:
    p = root / "tools" / "hf_train_sand3d_v6_rlvr.py"
    src = p.read_text(encoding="utf-8")
    changed = False
    if "geom_problems, island_count = _geom_problems(" not in src:
        src = src.replace("    if n <= 1:\n        return out\n", "    if n <= 1:\n        return out, n\n", 1)
        src = src.replace(
            "    if len(comps) <= 1:\n        return out\n",
            "    if len(comps) <= 1:\n        return out, len(comps)\n",
            1,
        )
        src = src.replace(
            '        out.append(f"disconnected assembly: {len(grounded)} separate floor pieces for a single-object prompt: {\', \'.join(desc)}")\n    return out\n',
            '        out.append(f"disconnected assembly: {len(grounded)} separate floor pieces for a single-object prompt: {\', \'.join(desc)}")\n    return out, len(comps)\n',
            1,
        )
        src = src.replace(
            '            try:\n                problems.extend(_geom_problems(obj, mech, item.get("prompt") or ""))',
            '            island_count = None\n            try:\n                geom_problems, island_count = _geom_problems(obj, mech, item.get("prompt") or "")\n                problems.extend(geom_problems)',
            1,
        )
        src = src.replace(
            '                "fill_ratio": fill_ratio,\n                "problems": problems,',
            '                "fill_ratio": fill_ratio,\n                "island_count": island_count,\n                "problems": problems,',
            1,
        )
        changed = True
    if "--extra-s2" not in src:
        raise RuntimeError("tools/hf_train_sand3d_v6_rlvr.py is missing --extra-s2; pull main >= 4de33e6 first.")
    if changed:
        p.write_text(src, encoding="utf-8", newline="\n")
        return "patched _geom_problems tuple return (0a9c32b parity)"
    return "already at 0a9c32b parity"


def fix_boxcheck_if_present(root: Path) -> str:
    bc = root / "sand3d" / "programs" / "v7_openings" / "boxcheck.py"
    if not bc.is_file():
        return "v7_openings/boxcheck.py not present (skipped)"
    txt = bc.read_text(encoding="utf-8")
    fixed = txt.replace(
        "sys.path.insert(0,'os.path.dirname(os.path.abspath(__file__))')",
        "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))",
    )
    bc.write_text(fixed, encoding="utf-8", newline="\n")
    return "fixed quoted os.path.dirname bug in v7_openings/boxcheck.py"


def check_hf_hub_version() -> str:
    try:
        ver = importlib.metadata.version("huggingface_hub")
        parts = [int(x) for x in re.findall(r"\d+", ver)[:2]]
        ok = tuple(parts) >= (1, 8)
        return f"huggingface_hub=={ver} ({'OK for -v local dir mount' if ok else 'UPGRADE REQUIRED: pip install -U huggingface_hub>=1.8.0'})"
    except Exception:
        return "huggingface_hub not installed in active Python"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    root = resolve_root()
    print(f"[v7-patch] Repo root: {root}")
    if args.dry_run:
        print("[v7-patch] Dry run complete.")
        return

    msg_grpo = patch_grpo_reward(root)
    msg_trn = patch_trainer_tuple_return(root)
    msg_bc = fix_boxcheck_if_present(root)

    (root / "tools" / "rescore_fixed.py").write_text(RESCORE_FIXED_CODE, encoding="utf-8", newline="\n")
    (root / "tools" / "build_v7_rows.py").write_text(BUILD_V7_ROWS_CODE, encoding="utf-8", newline="\n")
    (root / "tools" / "retry_wishlist.py").write_text(RETRY_WISHLIST_CODE, encoding="utf-8", newline="\n")

    progs = root / "sand3d" / "programs"
    (progs / "door_interior_36x80_in_wall.py").write_text(DOOR_PROGRAM, encoding="utf-8", newline="\n")
    (progs / "window_fixed_3050_vinyl.py").write_text(WINDOW_PROGRAM, encoding="utf-8", newline="\n")
    (progs / "mirror_wall_poplar_21x36.py").write_text(MIRROR_PROGRAM, encoding="utf-8", newline="\n")

    summary = {
        "grpo_reward_v6": msg_grpo,
        "hf_train_sand3d_v6_rlvr": msg_trn,
        "boxcheck_fix": msg_bc,
        "installed_tools": ["tools/rescore_fixed.py", "tools/build_v7_rows.py", "tools/retry_wishlist.py"],
        "installed_openings": [
            "sand3d/programs/door_interior_36x80_in_wall.py",
            "sand3d/programs/window_fixed_3050_vinyl.py",
            "sand3d/programs/mirror_wall_poplar_21x36.py",
        ],
        "hf_cli_check": check_hf_hub_version(),
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
