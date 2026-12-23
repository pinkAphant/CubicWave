#!/usr/bin/env python3
"""Build clean, zero-Z-fight v7 Stage-2 SFT rows in BOTH studio (`format_user_spec`) and batch (`format_grpo_example`) templates.

  python tools/build_v7_rows.py
  python tools/build_v7_rows.py --also renders/wishlist_retry --max-box-error 0.05
"""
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

BANNED_NEG_RE = re.compile(r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.I)


def sanitize_affirmative(text: str) -> str:
    repls = [
        (r"\bdo not\b", "omit"),
        (r"\bdon't\b", "omit"),
        (r"\bnever\b", "always omit"),
        (r"\bcannot\b", "stays unable to"),
        (r"\bcan't\b", "stays unable to"),
        (r"\bavoid\b", "prevent"),
        (r"\bprohibited\b", "excluded"),
        (r"\bforbidden\b", "excluded"),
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
    return "\n".join(lines)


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
            got, want = (list(map(float, g.split(","))) for g in re.findall(r"\[([^\]]+)\]", r)[:2])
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
        code = picked[pid].read_text(encoding="utf-8").rstrip("\n")
        q_row = queue[pid]
        rows_out.append(
            {
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": user_text_batch(q_row)},
                    {"role": "assistant", "content": f"```python\n{code}\n```"},
                ]
            }
        )
        if not args.single_template:
            rows_out.append(
                {
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": user_text_studio(q_row)},
                        {"role": "assistant", "content": f"```python\n{code}\n```"},
                    ]
                }
            )

    openings_added = 0
    worker = RF.bpy_worker_source()
    py_exe = RF.default_py()
    for oref in OPENING_REFS:
        op_path = ROOT / "sand3d" / "programs" / f"{oref['id']}.py"
        if op_path.is_file() and oref["id"] not in bench:
            ocode = op_path.read_text(encoding="utf-8").rstrip("\n")
            sc = RF.score_codes(worker, py_exe, [(oref, ocode)])[0]
            oreasons = sc.get("reasons") or []
            if (
                sc["new"] < args.accept
                or (not args.allow_zfight and any("zfight" in r for r in oreasons))
                or (args.max_box_error is not None and box_error(sc) > args.max_box_error)
            ):
                raise RuntimeError(
                    f"Opening reference {oref['id']} failed strict v7 gate: score={sc['new']} reasons={oreasons}"
                )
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
                            {"role": "assistant", "content": f"```python\n{ocode}\n```"},
                        ]
                    }
                )
            openings_added += 1

    for idx, row in enumerate(rows_out):
        m = BANNED_NEG_RE.search(row["messages"][1]["content"])
        if m:
            raise AssertionError(f"Negative phrasing {m.group(0)!r} in row {idx}")

    out_jsonl = out_dir / "stage2_train_wishlist_v7.jsonl"
    with out_jsonl.open("w", encoding="utf-8", newline="\n") as f:
        for row in rows_out:
            f.write(json.dumps(row) + "\n")

    keep_file = out_dir.parent / "v7_keep_ids.txt"
    keep_file.write_text("\n".join(sorted(picked)) + "\n", encoding="utf-8", newline="\n")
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
