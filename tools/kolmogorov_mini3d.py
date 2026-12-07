#!/usr/bin/env python3
"""Local Apple Silicon MLX mini-LLM + LoRA trainer + compiler-verified generator for `sand3d`.

Presets (4-bit MLX on Metal GPU, zero cloud API tokens):
  abliterated-4b  mlx-community/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-4bit (default, rank-1 refusal removed)
  glb-coder-4b    Chandrasekar/Qwen3.5-4B-GLB-3D-Coder-Sirpi-MLX-4bit (ccore GLB-3D-Coder fine-tune)
  coder-7b        mlx-community/Qwen2.5-Coder-7B-Instruct-4bit

Examples:
  .venv-mini3d/bin/python tools/kolmogorov_mini3d.py doctor
  .venv-mini3d/bin/python tools/kolmogorov_mini3d.py build-dataset --hf-articraft 40 --hf-cad 40
  .venv-mini3d/bin/python tools/kolmogorov_mini3d.py train-lora --iters 80
  .venv-mini3d/bin/python tools/kolmogorov_mini3d.py generate --id hf_acorn_lantern \
      --prompt "Fae acorn street lantern: dark walnut post, brass cap with hanging ring, glowing amber acorn globe" \
      --dims 420,420,1350
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SAND3D_PY = (
    ROOT / ".venv-sand3d" / "Scripts" / "python.exe"
    if os.name == "nt"
    else ROOT / ".venv-sand3d" / "bin" / "python"
)
MINI3D_PY = (
    ROOT / ".venv-mini3d" / "Scripts" / "python.exe"
    if os.name == "nt"
    else ROOT / ".venv-mini3d" / "bin" / "python"
)
SYSTEM_PROMPT_PATH = ROOT / "prompts" / "sand3d-kolmogorov-system.md"
MANIFEST_PATH = ROOT / "out_sand3d" / "manifest.json"
PROGRAMS_DIR = ROOT / "sand3d" / "programs"
LORA_ROOT = ROOT / "LoRAs" / "sand3d_mlx"
DATA_DIR = LORA_ROOT / "data"
ADAPTER_DIR = LORA_ROOT / "adapters"
OUT_HF_DIR = ROOT / "out_sand3d_hf"

PRESETS: dict[str, str] = {
    "abliterated-4b": "mlx-community/Huihui-Qwen3.5-4B-Claude-4.6-Opus-abliterated-4bit",
    "glb-coder-4b": "Chandrasekar/Qwen3.5-4B-GLB-3D-Coder-Sirpi-MLX-4bit",
    "coder-7b": "mlx-community/Qwen2.5-Coder-7B-Instruct-4bit",
}

HF_PARQUETS: dict[str, str] = {
    "articraft": "hf://datasets/Sandflow/sand3d-articraft/data/**/*.parquet",
    "cad": "hf://datasets/Sandflow/sand3d-cad/data/**/*.parquet",
    "simready": "hf://datasets/Sandflow/sand3d-simready/data/**/*.parquet",
}


def resolve_model(spec: str) -> str:
    return PRESETS.get(spec, spec)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_docstring(code: str) -> str:
    try:
        tree = ast.parse(code)
        doc = ast.get_docstring(tree) or ""
        return " ".join(doc.strip().splitlines()[:3]).strip()
    except SyntaxError:
        return ""


def strip_code_fences(raw: str) -> str:
    text = re.sub(r"<think>.*?</think>", "", raw, flags=re.DOTALL).strip()
    blocks = re.findall(r"```(?:python|py)?\s*\n(.*?)```", text, flags=re.DOTALL)
    for b in reversed(blocks):
        if "def build(" in b or "import sand3d" in b:
            return b.strip() + "\n"
    if blocks:
        return blocks[-1].strip() + "\n"
    idx = text.find("import ")
    doc_idx = text.find('"""')
    if 0 <= doc_idx < (idx if idx >= 0 else 10**9):
        return text[doc_idx:].strip() + "\n"
    if idx >= 0:
        return text[idx:].strip() + "\n"
    return text.strip() + "\n"


def format_user_spec(
    piece_id: str,
    description: str,
    dims_mm: list[float] | None = None,
    joints: list[str] | None = None,
    tri_budget: int | None = None,
) -> str:
    lines = [f"Piece ID: `{piece_id}`", f"Brief: {description}"]
    if dims_mm:
        d_str = " x ".join(f"{round(d)}" if abs(d - round(d)) < 1e-3 else f"{d:.3f}" for d in dims_mm)
        lines.append(f"Target bounding-box extents (sorted mm): {d_str} mm (floor seated at z = 0)")
    if joints:
        lines.append(f"Required named joints (`s3d.joint`): {', '.join(joints)}")
    else:
        lines.append("Articulation: static rigid assembly")
    if tri_budget:
        lines.append(f"Triangle budget: <= {tri_budget} tris")
    lines.append("Write the complete `sand3d` Python module defining `def build():`.")
    return "\n".join(lines)


def collect_local_corpus(max_chars: int = 8500) -> list[dict]:
    if not MANIFEST_PATH.exists():
        return []
    raw_manifest = json.loads(MANIFEST_PATH.read_text())
    entries = raw_manifest.get("pieces", []) if isinstance(raw_manifest, dict) else raw_manifest
    records: list[dict] = []
    seen: set[str] = set()
    for entry in entries:
        if not entry.get("ok"):
            continue
        rel = entry.get("program", "")
        prog_path = ROOT / rel
        if not rel or not prog_path.exists() or rel in seen:
            continue
        seen.add(rel)
        code = prog_path.read_text()
        if len(code) > max_chars or "def build(" not in code:
            continue
        # Skip programs importing sibling local helpers so every SFT sample is 100% self-contained
        if re.search(r"^\s*(?:from|import)\s+(?:_[a-zA-Z0-9_]+|c12_[a-z0-9_]+|dock_common|court_kit|court_scene_kit|urban_prop_kit|export_khr)\b", code, flags=re.MULTILINE):
            continue
        piece_id = prog_path.stem
        doc = extract_docstring(code) or f"{entry.get('family', 'sand3d')} piece {piece_id.replace('_', ' ')}"
        records.append(
            {
                "id": piece_id,
                "source": "cubicwave",
                "description": doc,
                "dims_mm": entry.get("target_mm") or entry.get("authored_dims_mm"),
                "joints": entry.get("joints") or [],
                "tri_budget": entry.get("tri_budget"),
                "code": code.strip() + "\n",
            }
        )
    # Include unmanifested standalone programs in sand3d/programs/ (e.g. fae_prop_snail_mailbox)
    if PROGRAMS_DIR.exists():
        for prog_path in sorted(PROGRAMS_DIR.glob("*.py")):
            rel = f"sand3d/programs/{prog_path.name}"
            if rel in seen or prog_path.name.startswith("_"):
                continue
            code = prog_path.read_text()
            if len(code) > max_chars or "def build(" not in code:
                continue
            if re.search(r"^\s*(?:from|import)\s+(?:_[a-zA-Z0-9_]+|c12_[a-z0-9_]+|dock_common|court_kit|court_scene_kit|urban_prop_kit|export_khr)\b", code, flags=re.MULTILINE):
                continue
            seen.add(rel)
            piece_id = prog_path.stem
            doc = extract_docstring(code) or piece_id.replace("_", " ")
            records.append(
                {
                    "id": piece_id,
                    "source": "cubicwave",
                    "description": doc,
                    "dims_mm": None,
                    "joints": [],
                    "tri_budget": None,
                    "code": code.strip() + "\n",
                }
            )
    return records


WORK_ORDER_GLOBS = ("docs/*work-orders*.md", "docs/*work-order*.md", "prompts/*.md")
_GEOM_CALL = re.compile(r"s3d\.(box|cylinder|cone|sphere|extrude|revolve|loft|wedge|tube|torus|dome|poly)\(")


def is_thin_wrapper(code: str) -> bool:
    """True for 5-line programs that only delegate to a sibling builder (teach no geometry)."""
    return not _GEOM_CALL.search(code)


def collect_work_order_briefs(program_ids: set[str], max_brief_chars: int = 1800) -> dict[str, list[str]]:
    """Map program id -> human work-order brief sections (docs/prompts) that name it."""
    briefs: dict[str, list[str]] = {}
    files: list[Path] = []
    for pat in WORK_ORDER_GLOBS:
        files.extend(sorted(ROOT.glob(pat)))
    for f in dict.fromkeys(files):
        if f.name == SYSTEM_PROMPT_PATH.name:
            continue
        text = f.read_text(errors="ignore")
        for sec in re.split(r"(?m)^(?=#{2,3} )", text):
            if len(sec) < 120:
                continue
            ids = set(re.findall(r"sand3d/programs/([a-z0-9_]+)\.py", sec))
            ids |= {t for t in re.findall(r"`([a-z0-9_]+)`", sec) if t in program_ids}
            ids &= program_ids
            if not ids:
                continue
            brief = re.sub(r"\n{3,}", "\n\n", sec.strip())[:max_brief_chars]
            for pid in ids:
                briefs.setdefault(pid, []).append(brief)
    return briefs


def collect_hf_samples(dataset: str, limit: int, max_chars: int = 6000) -> list[dict]:
    if limit <= 0:
        return []
    import duckdb

    con = duckdb.connect()
    pat = HF_PARQUETS[dataset]
    rows = con.execute(
        """
        SELECT id, family, entry, n_joints, program
        FROM read_parquet(?)
        WHERE f_score >= 0.92 AND entry IS NOT NULL AND length(program) BETWEEN 180 AND ?
        LIMIT ?
        """,
        [pat, max_chars, limit],
    ).fetchall()
    out: list[dict] = []
    for rid, fam, entry, nj, program in rows:
        ename = str(entry or "model")
        code = program.rstrip() + f"\n\n\ndef build():\n    return {ename}()\n"
        desc = f"{fam or dataset} {ename.replace('_', ' ')} ({rid})"
        out.append(
            {
                "id": f"hf_{ename}_{str(rid)[:8]}",
                "source": f"sandflow_{dataset}",
                "description": desc,
                "dims_mm": None,
                "joints": [],
                "tri_budget": None,
                "code": code,
            }
        )
    return out


_STOPWORDS = {
    "a", "an", "the", "with", "and", "or", "at", "on", "in", "of", "to", "for",
    "top", "base", "bottom", "low", "poly", "facet", "seated", "z", "0", "mm",
}


def retrieve_few_shot(query: str, corpus: list[dict], k: int = 2, require_joints: bool = False) -> list[dict]:
    if k <= 0 or not corpus:
        return []
    q_tokens = set(re.findall(r"[a-z0-9]+", query.lower())) - _STOPWORDS
    scored: list[tuple[float, int, dict]] = []
    for idx, item in enumerate(corpus):
        if len(item["code"]) > 4200:
            continue
        if require_joints and not item["joints"]:
            continue
        hay = f"{item['id']} {item['description']}".lower()
        h_tokens = set(re.findall(r"[a-z0-9]+", hay)) - _STOPWORDS
        overlap = len(q_tokens & h_tokens)
        joint_bonus = 1.5 if (require_joints and item["joints"]) else 0.0
        brevity_bonus = max(0.0, 0.5 - len(item["code"]) / 9000.0)
        scored.append((overlap + joint_bonus + brevity_bonus, -idx, item))
    scored.sort(reverse=True)
    return [x[2] for x in scored[:k]]


def run_compile_check(
    prog_path: Path,
    out_glb: Path,
    dims_mm: list[float] | None = None,
    joints: list[str] | None = None,
    dims_tol_mm: float = 2.0,
) -> dict:
    """Compile `prog_path` inside `.venv-sand3d`, check world extents/floor/wafer/KHR, and run Khronos validator."""
    prog_path = prog_path.resolve()
    out_glb = out_glb.resolve()
    out_glb.parent.mkdir(parents=True, exist_ok=True)

    probe = r"""
import importlib.util, json, sys
from pathlib import Path
root = Path(sys.argv[1])
prog_path = Path(sys.argv[2])
out_glb = Path(sys.argv[3])
want_dims = json.loads(sys.argv[4])
want_joints = json.loads(sys.argv[5])
tol_mm = float(sys.argv[6])

sys.path.insert(0, str(root / "sand3d"))
sys.path.insert(0, str(root / "tools"))
sys.path.insert(0, str(root / "sand3d" / "programs"))

import bpy, sand3d as s3d
from export_khr import export_piece
from sand3d import joints as s3d_J
from sand3d.urdf import Mechanism as s3d_Mechanism
from verify_kit import read_glb
from build_and_check import world_extents_m, SUFFIX

s3d.empty_scene()
spec = importlib.util.spec_from_file_location(prog_path.stem, prog_path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
if not hasattr(mod, "build"):
    raise RuntimeError("Module does not define `def build():`")
obj = mod.build()
s3d.at(obj, z=0)
try:
    _zlo = s3d.bbox(obj, "-Z").origin[2]
    if abs(_zlo) > 1e-4:
        s3d.at(obj, z=-_zlo)
except Exception:
    pass

meta = dict(getattr(mod, "PIECE_META", None) or {})
if "no_collider" in meta and isinstance(meta["no_collider"], list):
    known_names = {o.name for o in bpy.data.objects}
    meta["no_collider"] = [n for n in meta["no_collider"] if n in known_names and not any(
        getattr(j, "child", None) == n for j in getattr(s3d._core, "JOINTS", [])
    )]
    if not meta["no_collider"]:
        meta.pop("no_collider", None)
summary = export_piece(obj, out_glb, meta=meta)
doc, blob, errs = read_glb(out_glb)
problems = [f"glb_parse: {e}" for e in errs]

lo, hi = world_extents_m(doc, blob)
if lo is None or hi is None:
    problems.append("exported GLB contains zero mesh vertices")
    wmm = [0.0, 0.0, 0.0]
    raw_dims_mm = [0.0, 0.0, 0.0]
else:
    raw_dims_mm = [round((hi[k] - lo[k]) * 1000.0, 2) for k in range(3)]
    wmm = sorted(raw_dims_mm)
    if abs(lo[1]) > 1e-3:
        problems.append(f"world floor Y={lo[1]:.4f} m (must be 0.000 m; seat base at z=0)")
    if want_dims:
        sw = sorted(float(x) for x in want_dims)
        if any(abs(a - b) > tol_mm for a, b in zip(wmm, sw)):
            problems.append(f"world sorted extents {wmm} mm != target {sw} mm (tol {tol_mm} mm)")

# Anti-wafer, Per-Island Connectivity (catches s3d.join floating islands), & Coplanar Z-Fight gates in mm
wafers = []
mesh_aabbs = []
island_aabbs = []
island_bvhs = []
island_objs = []
mesh_fill_ratio = {}
total_solid_vol = 0.0
coplanar_faces = []  # (obj_name, nx, ny, nz, d_plane, u0, u1, v0, v1)
import bmesh, mathutils
from mathutils.bvhtree import BVHTree
from collections import deque
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.type == "MESH":
        dims_b = [round(d, 2) for d in o.dimensions]
        if min(dims_b) < 8.0 and not any(k in o.name.lower() for k in ("paper", "glass", "pane", "blade", "keyhole", "label", "decal", "screen", "mirror", "slat", "louver")):
            wafers.append(f"{o.name}({min(dims_b)}mm)")
        pts = [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
        b_lo = [min(p[k] for p in pts) for k in range(3)]
        b_hi = [max(p[k] for p in pts) for k in range(3)]
        mesh_aabbs.append((o.name, b_lo, b_hi))
        aabb_v = max(1.0, (b_hi[0] - b_lo[0]) * (b_hi[1] - b_lo[1]) * (b_hi[2] - b_lo[2]))
        bm_tmp = bmesh.new()
        bm_tmp.from_mesh(o.data)
        bm_tmp.transform(o.matrix_world)
        bm_tmp.normal_update()
        bm_tmp.verts.ensure_lookup_table()
        bm_tmp.faces.ensure_lookup_table()
        obj_vol = abs(bm_tmp.calc_volume())
        total_solid_vol += obj_vol
        mesh_fill_ratio[o.name] = obj_vol / aabb_v

        # Collect individual planar outward faces (area >= 25 mm^2) BEFORE triangulate for exact Z-fighting check
        for f in bm_tmp.faces:
            if f.calc_area() < 25.0:
                continue
            n = f.normal
            if n.length < 1e-6:
                continue
            nq = (round(n.x, 2), round(n.y, 2), round(n.z, 2))
            d_pl = round(n.dot(f.calc_center_median()), 1)
            dom = max(range(3), key=lambda k: abs(n[k]))
            ax_u, ax_v = ((1, 2) if dom == 0 else ((0, 2) if dom == 1 else (0, 1)))
            us = [fv.co[ax_u] for fv in f.verts]
            vs = [fv.co[ax_v] for fv in f.verts]
            coplanar_faces.append((o.name, nq, d_pl, ax_u, ax_v, min(us), max(us), min(vs), max(vs)))

        # Triangulate and decompose into topological vertex islands with exact BVHTree surface trees
        bmesh.ops.triangulate(bm_tmp, faces=bm_tmp.faces[:])
        bm_tmp.normal_update()
        bm_tmp.verts.ensure_lookup_table()
        bm_tmp.faces.ensure_lookup_table()

        seen_v = set()
        isl_idx = 0
        for v in bm_tmp.verts:
            if v.index in seen_v:
                continue
            comp_v_idxs = []
            q_v = deque([v])
            seen_v.add(v.index)
            while q_v:
                cv = q_v.popleft()
                comp_v_idxs.append(cv.index)
                for e in cv.link_edges:
                    nv = e.other_vert(cv)
                    if nv.index not in seen_v:
                        seen_v.add(nv.index)
                        q_v.append(nv)
            if comp_v_idxs:
                v_set = set(comp_v_idxs)
                remap = {old_i: new_i for new_i, old_i in enumerate(comp_v_idxs)}
                c_verts = [bm_tmp.verts[old_i].co.copy() for old_i in comp_v_idxs]
                c_verts_inf = [(bm_tmp.verts[old_i].co + bm_tmp.verts[old_i].normal * 0.65).copy() for old_i in comp_v_idxs]
                c_tris = [[remap[fv.index] for fv in f.verts] for f in bm_tmp.faces if f.verts[0].index in v_set]
                ilo = [min(p[k] for p in c_verts) for k in range(3)]
                ihi = [max(p[k] for p in c_verts) for k in range(3)]
                lbl = o.name if isl_idx == 0 else f"{o.name}#island{isl_idx}"
                island_aabbs.append((lbl, ilo, ihi))
                island_objs.append(o.as_pointer())
                if c_tris:
                    t_raw = BVHTree.FromPolygons(c_verts, c_tris, epsilon=0.65)
                    t_inf = BVHTree.FromPolygons(c_verts_inf, c_tris, epsilon=0.65)
                else:
                    t_raw = t_inf = None
                island_bvhs.append((t_raw, t_inf, c_verts))
                isl_idx += 1

        bm_tmp.free()
if wafers:
    problems.append(f"thin sub-8mm part(s) require >=10mm thickness: {', '.join(wafers[:5])}")

# Building hollow-interior gate: reject solid un-hollowed blocks disguised as buildings
_bldg_keys = ("cabin", "house", "room", "hut", "shack", "cottage", "bungalow", "villa", "tower", "booth", "kiosk", "garage", "barn", "shed")
if any(k in prog_path.stem.lower() for k in _bldg_keys):
    for _mo in bpy.data.objects:
        if _mo.type != "MESH":
            continue
        _d = _mo.dimensions
        if min(_d) <= 1500.0:
            continue
        _aabb_vol = max(1.0, _d[0] * _d[1] * _d[2])
        _bm = bmesh.new()
        _bm.from_mesh(_mo.data)
        _mvol = abs(_bm.calc_volume())
        _bm.free()
        if (_mvol / _aabb_vol) > 0.40:
            problems.append(f"solid un-hollowed block '{_mo.name}' for a building ({_mvol/_aabb_vol:.0%} of AABB): construct hollow walls with cut doorway/aperture")
            break

# Open-frame / hollow-bore archetype gate: reject solid bounding-box proxy bricks on tables, chairs, racks, rolls, cinderblocks
_open_frame_keys = ("table", "stool", "chair", "bench", "rack", "shelf", "cart", "trolley", "stand", "sawhorse", "ladder", "cinderblock", "tape_roll", "tube")
_solid_exempt = ("slab", "apron", "road", "sidewalk", "mat", "rug", "pillow", "cushion", "mattress", "book")
_stem_l = prog_path.stem.lower()
if mesh_aabbs and any(k in _stem_l for k in _open_frame_keys) and not any(ek in _stem_l for ek in _solid_exempt):
    _glo = [min(b[1][k] for b in mesh_aabbs) for k in range(3)]
    _ghi = [max(b[2][k] for b in mesh_aabbs) for k in range(3)]
    _gvol = max(1.0, (_ghi[0] - _glo[0]) * (_ghi[1] - _glo[1]) * (_ghi[2] - _glo[2]))
    _max_fill = 0.72 if ("cinderblock" in _stem_l or "tape_roll" in _stem_l) else 0.58
    if (total_solid_vol / _gvol) > _max_fill:
        problems.append(
            f"solid bounding-box fill ratio {total_solid_vol/_gvol:.0%} exceeds {_max_fill:.0%} for open-frame/hollow piece '{prog_path.stem}': "
            f"build distinct legs, rails, or cut hollow core apertures rather than a solid outer box"
        )

# Exact BVHTree surface-to-surface <= 0.65 mm single-assembly connectivity check (catches hollow-ring floaters & split islands)
def _islands_touch(i_a, i_b, tol=0.65):
    _, alo, ahi = island_aabbs[i_a]
    _, blo, bhi = island_aabbs[i_b]
    if not all(min(ahi[k], bhi[k]) + tol >= max(alo[k], blo[k]) for k in range(3)):
        return False
    ta, tai, pa = island_bvhs[i_a]
    tb, tbi, pb = island_bvhs[i_b]
    if ta is None or tb is None:
        return True
    if ta.overlap(tb) or tai.overlap(tbi) or tai.overlap(tb) or ta.overlap(tbi):
        return True
    for p in pa:
        loc, _, _, d = tb.find_nearest(p, tol)
        if loc is not None and d <= tol:
            return True
    for p in pb:
        loc, _, _, d = ta.find_nearest(p, tol)
        if loc is not None and d <= tol:
            return True
    return False

if len(island_aabbs) > 1:
    # Build kinematic joint parent<->body adjacency so jointed doors/drawers/sashes with shadow reveals connect via their KHR joint anchor
    _joint_adj = {}
    try:
        _root_ob = getattr(obj, "root", obj)
        _mech = s3d_Mechanism(_root_ob)
        _body_of = {ob.as_pointer(): _mech.body(ob) for ob in _mech.members}
        _obj_to_isls = {}
        for _ii, _optr in enumerate(island_objs):
            _obj_to_isls.setdefault(_optr, []).append(_ii)
        _body_isls = {}
        for ob in _mech.members:
            if ob.type != "MESH":
                continue
            _b = _body_of.get(ob.as_pointer())
            if _b is not None:
                _body_isls.setdefault(_b.as_pointer(), []).extend(_obj_to_isls.get(ob.as_pointer(), []))
        for _b in _mech.bodies:
            _par = s3d_J.parent_of(_b)
            if _par is None:
                continue
            _p_isls = _obj_to_isls.get(_par.as_pointer(), [])
            _b_isls = _body_isls.get(_b.as_pointer(), [])
            if _p_isls and _b_isls:
                # Link the parent island to any island of _b that touches the pivot OR has largest volume in _b
                _b_main = max(_b_isls, key=lambda idx: (island_aabbs[idx][2][0] - island_aabbs[idx][1][0] + 1.0)
                              * (island_aabbs[idx][2][1] - island_aabbs[idx][1][1] + 1.0)
                              * (island_aabbs[idx][2][2] - island_aabbs[idx][1][2] + 1.0))
                for _pi in _p_isls:
                    _joint_adj.setdefault(_pi, set()).add(_b_main)
                    _joint_adj.setdefault(_b_main, set()).add(_pi)
    except Exception:
        pass

    floor_roots = [idx for idx, (_, blo, _) in enumerate(island_aabbs) if blo[2] <= 0.65]
    if floor_roots:
        root0 = max(
            floor_roots,
            key=lambda idx: (island_aabbs[idx][2][0] - island_aabbs[idx][1][0] + 1.0)
            * (island_aabbs[idx][2][1] - island_aabbs[idx][1][1] + 1.0)
            * (island_aabbs[idx][2][2] - island_aabbs[idx][1][2] + 1.0),
        )
        visited = {root0}
        stack = [root0]
        while stack:
            cur = stack.pop()
            for j in range(len(island_aabbs)):
                if j in visited:
                    continue
                if j in _joint_adj.get(cur, ()) or _islands_touch(cur, j):
                    visited.add(j)
                    stack.append(j)
        floating_idxs = [j for j in range(len(island_aabbs)) if j not in visited]
        if floating_idxs:
            conn_lo = [round(min(island_aabbs[i][1][k] for i in visited), 1) for k in range(3)]
            conn_hi = [round(max(island_aabbs[i][2][k] for i in visited), 1) for k in range(3)]
            fl_desc = [
                f"{island_aabbs[j][0]}(x={island_aabbs[j][1][0]:.0f}..{island_aabbs[j][2][0]:.0f}, "
                f"y={island_aabbs[j][1][1]:.0f}..{island_aabbs[j][2][1]:.0f}, "
                f"z={island_aabbs[j][1][2]:.0f}..{island_aabbs[j][2][2]:.0f})"
                for j in floating_idxs[:6]
            ]
            problems.append(
                f"disconnected floating mesh(es) require flush 0mm surface contact with main structure "
                f"(connected AABB x={conn_lo[0]}..{conn_hi[0]}, y={conn_lo[1]}..{conn_hi[1]}, z={conn_lo[2]}..{conn_hi[2]} mm): {', '.join(fl_desc)}"
            )

# Inter-object coplanar same-normal Z-fighting check (flush butt joints have opposite normals dot=-1 and pass cleanly)
zfights = []
seen_zf_pairs = set()
for i in range(len(coplanar_faces)):
    na, nqa, da, ua, va, u0a, u1a, v0a, v1a = coplanar_faces[i]
    for j in range(i + 1, len(coplanar_faces)):
        nb, nqb, db, ub, vb, u0b, u1b, v0b, v1b = coplanar_faces[j]
        if na == nb or ua != ub or va != vb:
            continue
        pair_key = (min(na, nb), max(na, nb))
        if pair_key in seen_zf_pairs:
            continue
        if abs(da - db) > 0.35:
            continue
        dot_n = nqa[0] * nqb[0] + nqa[1] * nqb[1] + nqa[2] * nqb[2]
        if dot_n < 0.99:
            continue
        ov_u = min(u1a, u1b) - max(u0a, u0b)
        ov_v = min(v1a, v1b) - max(v0a, v0b)
        if ov_u > 6.0 and ov_v > 6.0:
            su_a, sv_a = max(u1a - u0a, 1.0), max(v1a - v0a, 1.0)
            su_b, sv_b = max(u1b - u0b, 1.0), max(v1b - v0b, 1.0)
            # Exempt orthogonal crossed stile/rail or drawer-wall rim corners (e.g. 16x400 crossing 380x16 -> 16x16 corner)
            crossed_strips = (
                (su_a >= 2.0 * sv_a and sv_b >= 2.0 * su_b and ov_u <= su_b + 2.0 and ov_v <= sv_a + 2.0 and min(ov_u, ov_v) <= 90.0)
                or (sv_a >= 2.0 * su_a and su_b >= 2.0 * sv_b and ov_u <= su_a + 2.0 and ov_v <= sv_b + 2.0 and min(ov_u, ov_v) <= 90.0)
            )
            if crossed_strips:
                continue
            seen_zf_pairs.add(pair_key)
            zfights.append(f"{na} & {nb} share coplanar outer plane (offset one face by >=4mm or trim cleanly)")
if zfights:
    problems.append(f"coplanar overlapping faces causing Z-fighting: {'; '.join(zfights[:4])}")

if len(mesh_aabbs) > 1:
    # Catch swallowed / buried parts whose AABB lies 100% inside a SOLID (>78% filled) host part's AABB,
    # allowing flush surface/aperture details (glass panes, knobs, keyholes) that sit on >=1 outer face of the host.
    _surface_detail_keys = ("glass", "pane", "mirror", "knob", "handle", "latch", "lock", "keyhole", "hinge", "screen", "dial", "button")
    buried = []
    for i, (ni, loi, hii) in enumerate(mesh_aabbs):
        for j, (nj, loj, hij) in enumerate(mesh_aabbs):
            if i == j:
                continue
            if mesh_fill_ratio.get(nj, 1.0) <= 0.78:
                continue
            if all(loi[k] >= loj[k] - 0.1 and hii[k] <= hij[k] + 0.1 for k in range(3)):
                touches_outer_face = any(abs(loi[k] - loj[k]) <= 2.0 or abs(hii[k] - hij[k]) <= 2.0 for k in range(3))
                if touches_outer_face and any(dk in ni.lower() for dk in _surface_detail_keys):
                    continue
                buried.append(f"{ni} buried inside {nj}")
                break
    if buried:
        problems.append(f"enclosed mesh(es) require placement on the outer surface of host volume: {buried}")

dirty = [n.get("name") for n in doc.get("nodes", []) if SUFFIX.search(n.get("name", ""))]
if dirty:
    problems.append(f"duplicate .NNN node names (give each primitive a unique name): {dirty[:5]}")

if any(m.get("name") == "kit_default" for m in doc.get("materials", [])):
    problems.append("uncolored default material detected: assign explicit s3d.material(part, kind, color='#RRGGBB') on every solid")

if want_joints is not None and len(want_joints) > 0:
    got_j = summary.get("joints", [])
    if set(got_j) != set(want_joints):
        problems.append(f"joints exported {got_j} != required {want_joints}")

tris = sum(
    doc["accessors"][prim["indices"]]["count"] // 3
    for m in doc.get("meshes", [])
    for prim in m["primitives"]
)
preview_png = out_glb.with_suffix(".png")
if not problems and mesh_aabbs:
    import math as _m
    lo_v = mathutils.Vector([min(b[1][k] for b in mesh_aabbs) for k in range(3)])
    hi_v = mathutils.Vector([max(b[2][k] for b in mesh_aabbs) for k in range(3)])
    c = (lo_v + hi_v) / 2.0
    span = max(10.0, max(hi_v - lo_v))
    r = span * 2.2
    az, el = 38.0, 20.0
    cam = bpy.data.cameras.new("mini3d_cam")
    cam_obj = bpy.data.objects.new("mini3d_cam", cam)
    bpy.context.scene.collection.objects.link(cam_obj)
    cam.lens = 50
    cam.clip_start = span / 1000.0
    cam.clip_end = span * 10.0
    cam_obj.location = (
        c.x + r * _m.cos(_m.radians(el)) * _m.sin(_m.radians(az)),
        c.y - r * _m.cos(_m.radians(el)) * _m.cos(_m.radians(az)),
        c.z + r * _m.sin(_m.radians(el)),
    )
    cam_obj.rotation_euler = (c - cam_obj.location).to_track_quat("-Z", "Y").to_euler()
    sc = bpy.context.scene
    sc.camera = cam_obj
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "FLAT"
    sc.display.shading.show_object_outline = True
    sc.render.resolution_x = sc.render.resolution_y = 768
    sc.display.shading.background_type = "VIEWPORT"
    sc.display.shading.background_color = (0.09, 0.09, 0.11)
    sc.render.filepath = str(preview_png)
    bpy.ops.render.render(write_still=True)

print("RESULT_JSON:" + json.dumps({
    "world_dims_sorted_mm": wmm,
    "world_xyz_mm": raw_dims_mm,
    "tris": tris,
    "nodes": len(doc.get("nodes", [])),
    "joints": summary.get("joints", []),
    "physics_joints": summary.get("physics_joints", 0),
    "preview_png": str(preview_png) if preview_png.exists() else None,
    "problems": problems,
}))
"""
    preview_png_host = out_glb.with_suffix(".png")
    if preview_png_host.exists():
        preview_png_host.unlink()
    if out_glb.exists():
        out_glb.unlink()

    proc = subprocess.run(
        [
            str(SAND3D_PY),
            "-c",
            probe,
            str(ROOT),
            str(prog_path),
            str(out_glb),
            json.dumps(dims_mm),
            json.dumps(joints),
            str(dims_tol_mm),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if proc.returncode != 0:
        tb = (proc.stderr or proc.stdout).strip()[-1800:]
        return {"ok": False, "stage": "sand3d_compile", "problems": [tb]}

    m = re.search(r"RESULT_JSON:(\{.*\})", proc.stdout)
    if not m:
        return {"ok": False, "stage": "probe_parse", "problems": [proc.stdout[-800:], proc.stderr[-800:]]}
    info = json.loads(m.group(1))

    # Official Khronos glTF-Validator JS API (`node_modules/gltf-validator`) on `out_glb`
    node_check = (
        "const fs=require('fs'), v=require('./node_modules/gltf-validator');"
        "v.validateBytes(new Uint8Array(fs.readFileSync(process.argv[1])),{maxIssues:100})"
        ".then(r=>{console.log(JSON.stringify(r.issues));process.exit(r.issues.numErrors===0?0:1);})"
        ".catch(e=>{console.error(e);process.exit(2);});"
    )
    vproc = subprocess.run(
        ["node", "-e", node_check, str(out_glb)],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    if vproc.returncode == 0:
        issues = json.loads(vproc.stdout.strip() or "{}")
        verdict = f"VALID (0 errors, {issues.get('numWarnings', 0)} warnings)"
    else:
        verdict = f"INVALID (rc={vproc.returncode})"
        info["problems"].append(f"Khronos gltf-validator failed: {(vproc.stdout + vproc.stderr)[-600:]}")
    info["validator"] = verdict
    info["ok"] = len(info["problems"]) == 0
    if not info["ok"] and out_glb.exists():
        out_glb.unlink()
    return info


def cmd_doctor(_args: argparse.Namespace) -> int:
    import mlx.core as mx
    import mlx_lm

    corpus = collect_local_corpus()
    adapter_file = ADAPTER_DIR / "adapters.safetensors"
    report = {
        "mlx_device": str(mx.default_device()),
        "mlx_lm_version": mlx_lm.__version__,
        "sand3d_python": SAND3D_PY.exists(),
        "system_prompt_exists": SYSTEM_PROMPT_PATH.exists(),
        "local_cubicwave_programs": len(corpus),
        "lora_dataset_ready": (DATA_DIR / "train.jsonl").exists(),
        "lora_adapter_ready": adapter_file.exists(),
        "presets": PRESETS,
    }
    print(json.dumps(report, indent=2))
    return 0 if report["sand3d_python"] and report["system_prompt_exists"] else 1


LORA_SFT_SYSTEM = (
    "You write deterministic `sand3d` 1.7.0 Python CAD programs in integer millimetres "
    "(seat lowest base at z=0, give every primitive a unique descriptive name and >=10mm thickness, "
    "carve cavities with `s3d.cut` or `s3d.shell`, and connect every part flush at 0mm contact). "
    "Commit directly to concrete dimensions for terse briefs, unpack parts as separate arguments to "
    "`s3d.assembly(id, *parts)` or `s3d.group(name, *parts)`, and return valid Python defining `def build():`."
)


def cmd_build_dataset(args: argparse.Namespace) -> int:
    sys_prompt = LORA_SFT_SYSTEM if not args.full_system else SYSTEM_PROMPT_PATH.read_text().strip()
    records = collect_local_corpus(max_chars=args.max_chars)
    wrappers = [r for r in records if is_thin_wrapper(r["code"])]
    records = [r for r in records if not is_thin_wrapper(r["code"])]
    wo_rows = 0
    short_rows = 0
    if getattr(args, "work_orders", True):
        briefs = collect_work_order_briefs({r["id"] for r in records})
        extra = []
        for r in records:
            for brief in briefs.get(r["id"], [])[:2]:
                extra.append({**r, "description": f"Work order:\n{brief}\n\nBuild the piece `{r['id']}`.",
                              "dims_mm": None, "joints": [], "tri_budget": None})
                wo_rows += 1
            # terse prompt: id/title only, so the model learns to fill in dimensions itself
            extra.append({**r, "description": r["id"].replace("_", " "), "dims_mm": None, "joints": [], "tri_budget": None})
            short_rows += 1
        records.extend(extra)
    local_n = len(records)
    print(json.dumps({"thin_wrappers_dropped": len(wrappers), "work_order_rows": wo_rows,
                      "programs_with_work_order": len({k for k in briefs}) if getattr(args, "work_orders", True) else 0,
                      "terse_rows": short_rows}), file=sys.stderr)
    if args.hf_articraft > 0:
        records.extend(collect_hf_samples("articraft", args.hf_articraft, max_chars=args.max_chars))
    if args.hf_cad > 0:
        records.extend(collect_hf_samples("cad", args.hf_cad, max_chars=args.max_chars))
    if getattr(args, "hf_simready", 0) > 0:
        records.extend(collect_hf_samples("simready", args.hf_simready, max_chars=args.max_chars))

    rng = random.Random(args.seed)
    rng.shuffle(records)
    # split by program id so the same program never appears in both train and eval
    uniq = sorted({r["id"] for r in records})
    rng.shuffle(uniq)
    n_ids = len(uniq)
    n_val_ids = max(8, int(n_ids * 0.06))
    n_test_ids = max(8, int(n_ids * 0.04))
    split_of = {pid: ("valid" if i < n_val_ids else "test" if i < n_val_ids + n_test_ids else "train")
                for i, pid in enumerate(uniq)}

    rows = []
    for r in records:
        user_msg = format_user_spec(
            r["id"],
            r["description"],
            dims_mm=r["dims_mm"],
            joints=r["joints"],
            tri_budget=r["tri_budget"],
        )
        rows.append(
            {
                "_split": split_of[r["id"]],
                "messages": [
                    {"role": "system", "content": sys_prompt},
                    {"role": "user", "content": user_msg},
                    {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
                ]
            }
        )

    n = len(rows)
    train_rows = [{"messages": x["messages"]} for x in rows if x["_split"] == "train"]
    valid_rows = [{"messages": x["messages"]} for x in rows if x["_split"] == "valid"]
    test_rows = [{"messages": x["messages"]} for x in rows if x["_split"] == "test"]

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for split_name, split_rows in (("train", train_rows), ("valid", valid_rows), ("test", test_rows)):
        out_f = DATA_DIR / f"{split_name}.jsonl"
        out_f.write_text("\n".join(json.dumps(x) for x in split_rows) + "\n")

    summary = {
        "total_examples": n,
        "cubicwave_local": local_n,
        "sandflow_hf": n - local_n,
        "splits": {"train": len(train_rows), "valid": len(valid_rows), "test": len(test_rows)},
        "data_dir": str(DATA_DIR),
    }
    (LORA_ROOT / "dataset_receipt.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


def cmd_train_lora(args: argparse.Namespace) -> int:
    if not (DATA_DIR / "train.jsonl").exists():
        print("Dataset missing; building default dataset first...", file=sys.stderr)
        cmd_build_dataset(argparse.Namespace(hf_articraft=30, hf_cad=30, max_chars=7500, seed=42))

    model_id = resolve_model(args.model)
    ADAPTER_DIR.mkdir(parents=True, exist_ok=True)
    cfg_path = LORA_ROOT / "lora_config.yaml"
    cfg_text = (
        f"model: \"{model_id}\"\n"
        f"train: true\n"
        f"fine_tune_type: lora\n"
        f"data: \"{DATA_DIR}\"\n"
        f"seed: 42\n"
        f"num_layers: {args.num_layers}\n"
        f"batch_size: {args.batch_size}\n"
        f"iters: {args.iters}\n"
        f"val_batches: 2\n"
        f"learning_rate: {args.lr}\n"
        f"steps_per_report: 10\n"
        f"steps_per_eval: {min(200, args.iters)}\n"
        f"save_every: {min(200, args.iters)}\n"
        f"adapter_path: \"{ADAPTER_DIR}\"\n"
        f"max_seq_length: {args.max_seq_length}\n"
        f"grad_checkpoint: true\n"
        f"clear_cache_threshold: 512\n"
        f"mask_prompt: true\n"
        f"lora_parameters:\n"
        f"  rank: {args.rank}\n"
        f"  dropout: 0.0\n"
        f"  scale: {float(args.rank * 2):.1f}\n"
    )
    cfg_path.write_text(cfg_text)

    t0 = time.time()
    cmd = [str(MINI3D_PY), "-m", "mlx_lm", "lora", "-c", str(cfg_path)]
    proc = subprocess.run(cmd, cwd=ROOT)
    elapsed = round(time.time() - t0, 2)
    if proc.returncode != 0:
        return proc.returncode

    adapter_file = ADAPTER_DIR / "adapters.safetensors"
    receipt = {
        "base_model": model_id,
        "adapter_path": str(adapter_file),
        "adapter_sha256": sha256_file(adapter_file) if adapter_file.exists() else None,
        "iters": args.iters,
        "rank": args.rank,
        "num_layers": args.num_layers,
        "elapsed_sec": elapsed,
    }
    (LORA_ROOT / "training_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))
    return 0


def _render_prompt(tokenizer, messages: list[dict], think: bool) -> str:
    kwargs = {"tokenize": False, "add_generation_prompt": True}
    try:
        prompt = tokenizer.apply_chat_template(messages, enable_thinking=think, **kwargs)
    except TypeError:
        prompt = tokenizer.apply_chat_template(messages, **kwargs)
    if not think and prompt.endswith("<think>\n"):
        prompt += "\n</think>\n\n"
    return prompt


def _primitive_names(code: str) -> set[str]:
    """Extract primitive names like s3d.box("name", ...) and assembly/group names."""
    names: set[str] = set()
    for m in re.finditer(
        r"s3d\.(?:box|cylinder|cone|sphere|tube|torus|dome|wedge|extrude|revolve|loft|polygon|circle|rect|ellipse|slot|poly)\s*\(\s*[\"']([^\"']+)[\"']",
        code,
    ):
        names.add(m.group(1))
    for m in re.finditer(r"s3d\.(?:assembly|group)\s*\(\s*[\"']([^\"']+)[\"']", code):
        names.add(m.group(1))
    return names


def _prompt_keywords(prompt: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", prompt.lower()) if len(t) > 2 and t not in _STOPWORDS}


def _name_sets_overlap(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def check_semantic_fidelity(
    code: str,
    prompt: str,
    few_shots: list[dict],
    dims_mm: list[float] | None,
    joints: list[str] | None,
) -> list[str]:
    """Cheap pre-compile gates: reject verbatim few-shot copies & prompt/keyword mismatch."""
    problems: list[str] = []
    gen_names = _primitive_names(code)

    # Gate 1: verbatim few-shot copy detection (observed bug: wall output for lantern prompt)
    for s in few_shots:
        shot_names = _primitive_names(s["code"])
        sim = _name_sets_overlap(gen_names, shot_names)
        if sim >= 0.5 and len(gen_names) >= 2:
            problems.append(
                f"possible verbatim few-shot copy of '{s['id']}' "
                f"(primitive overlap {sim:.0%}: {sorted(gen_names & shot_names)})"
            )
            break

    # Gate 2: prompt keywords must be reflected in primitive names
    pkw = _prompt_keywords(prompt)
    if pkw and gen_names:
        keyword_hit = any(
            any(kw in name or name in kw for name in gen_names) for kw in pkw
        )
        if not keyword_hit:
            problems.append(
                f"primitive names {sorted(gen_names)} do not reflect prompt keywords "
                f"{sorted(pkw)} (possible copied example instead of requested object)"
            )

    return problems


def _openai_chat(
    api_base: str,
    api_key: str,
    model: str,
    messages: list[dict],
    max_tokens: int,
    temp: float,
    rep_penalty: float,
    seed: int | None = None,
) -> tuple[str, int]:
    """Call an OpenAI-compatible LAN server (Ollama :11434/v1 or llama-server :8080/v1 on RTX 4070S)."""
    import urllib.request

    url = api_base.rstrip("/") + "/chat/completions"
    payload: dict = {
        "model": model,
        "messages": messages,
        "max_tokens": max_tokens,
        "temperature": temp,
        "top_p": 0.9,
    }
    if seed is not None:
        payload["seed"] = seed
    if rep_penalty and rep_penalty != 1.0:
        payload["repeat_penalty"] = rep_penalty
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key or 'ollama'}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=600) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    raw = data["choices"][0]["message"]["content"]
    out_tok = int((data.get("usage") or {}).get("completion_tokens") or max(1, len(raw) // 4))
    return raw, out_tok


def cmd_generate(args: argparse.Namespace) -> int:
    api_base = getattr(args, "api_base", "") or ""
    model_id = args.model if api_base else resolve_model(args.model)
    adapter_path = None
    model = tokenizer = generate = make_sampler = make_logits_processors = None
    if api_base:
        print(f"[mini3d] remote OpenAI backend api_base={api_base} model={model_id}", flush=True)
    else:
        from mlx_lm import generate, load
        from mlx_lm.sample_utils import make_logits_processors, make_sampler

        if not args.no_adapter:
            cand = Path(args.adapter) if args.adapter else ADAPTER_DIR
            if (cand / "adapters.safetensors").exists():
                adapter_path = str(cand)

        print(f"[mini3d] loading model={model_id} adapter={adapter_path}", flush=True)
        model, tokenizer = load(model_id, adapter_path=adapter_path)

    dims_mm = [float(x) for x in args.dims.split(",") if x.strip()] if args.dims else None
    joints = [x.strip() for x in args.joints.split(",") if x.strip()] if args.joints else None

    sys_prompt = LORA_SFT_SYSTEM if getattr(args, "sft_system", False) else SYSTEM_PROMPT_PATH.read_text().strip()
    corpus = collect_local_corpus()
    shots = retrieve_few_shot(
        f"{args.id} {args.prompt}",
        corpus,
        k=args.shots,
        require_joints=bool(joints),
    )

    messages: list[dict] = [{"role": "system", "content": sys_prompt}]
    for s in shots:
        messages.append(
            {
                "role": "user",
                "content": format_user_spec(s["id"], s["description"], s["dims_mm"], s["joints"], s["tri_budget"]),
            }
        )
        messages.append({"role": "assistant", "content": f"```python\n{s['code'].rstrip()}\n```"})

    messages.append(
        {
            "role": "user",
            "content": format_user_spec(args.id, args.prompt, dims_mm=dims_mm, joints=joints),
        }
    )

    out_dir = Path(args.out_dir).resolve() if args.out_dir else OUT_HF_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    prog_path = out_dir / f"{args.id}.py"
    glb_path = out_dir / f"{args.id}.glb"
    receipt_dir = out_dir / "receipts"
    receipt_dir.mkdir(parents=True, exist_ok=True)

    base_messages = list(messages)
    attempts = []
    last_check: dict = {}
    total_attempts = 1 + max(0, args.retries)
    logits_processors = (
        make_logits_processors(repetition_penalty=args.rep_penalty, repetition_context_size=64)
        if (not api_base and args.rep_penalty and args.rep_penalty > 1.0)
        else None
    )

    prior_errors: list[str] = []
    for attempt in range(1, total_attempts + 1):
        temp = args.temp if attempt == 1 else min(0.32, args.temp + 0.04 * (attempt - 1))
        attempt_seed = 4200 + attempt * 7919
        t0 = time.time()
        if api_base:
            raw, out_tokens = _openai_chat(
                api_base,
                getattr(args, "api_key", "ollama"),
                model_id,
                messages,
                args.max_tokens,
                temp,
                args.rep_penalty,
                seed=attempt_seed,
            )
            dt = max(1e-3, time.time() - t0)
        else:
            sampler = make_sampler(temp=temp, top_p=0.9)
            prompt_str = _render_prompt(tokenizer, messages, think=not args.no_think)
            raw = generate(
                model,
                tokenizer,
                prompt=prompt_str,
                max_tokens=args.max_tokens,
                sampler=sampler,
                logits_processors=logits_processors,
                verbose=False,
            )
            dt = max(1e-3, time.time() - t0)
            out_tokens = len(tokenizer.encode(raw))
        tok_s = round(out_tokens / dt, 1)

        code = strip_code_fences(raw)
        prog_path.write_text(code)

        # CHEAP SEMANTIC GATES (run before expensive Blender compile)
        semantic_problems = check_semantic_fidelity(
            code, args.prompt, shots, dims_mm, joints
        )
        if semantic_problems:
            check = {"ok": False, "stage": "semantic_fidelity", "problems": semantic_problems}
        else:
            check = run_compile_check(
                prog_path,
                glb_path,
                dims_mm=dims_mm,
                joints=joints,
                dims_tol_mm=args.dims_tol_mm,
            )
        last_check = check
        attempts.append(
            {
                "attempt": attempt,
                "tokens": out_tokens,
                "elapsed_sec": round(dt, 2),
                "tok_per_sec": tok_s,
                "ok": check["ok"],
                "problems": check.get("problems", []),
            }
        )
        print(
            f"[mini3d] attempt {attempt}/{total_attempts}: {out_tokens} tok @ {tok_s} tok/s -> "
            f"ok={check['ok']} {check.get('problems', [])}",
            flush=True,
        )
        if check["ok"]:
            break

        # Single-turn error-guided resampling: SFT models are trained on single-turn [system, user -> assistant];
        # putting broken assistant code in multi-turn history causes attention to copy broken tokens verbatim.
        err_short = "; ".join(p.strip().splitlines()[-1] for p in check.get("problems", []) if p.strip())[:500]
        if err_short and err_short not in prior_errors:
            prior_errors.append(err_short)
        positive_rules = [
            "`s3d.at(part, z=z0)` seats the bottom base at `z0` (`z0..z0+h`), and `x, y` centers at `(x, y)` (`x±w/2`, `y±d/2`).",
            "Place handles, knobs, and plates flush against the outer panel face at `y = y_host - d_host/2 - d_part/2`.",
            "Combine multi-material parts with `return s3d.assembly(id, *parts)` and group moving door/lid assemblies with `s3d.group(name, *parts)`.",
            "Create fresh dedicated cutter solids for `s3d.cut(host, cutter)` because `cut` and `join` consume tool arguments.",
            "Pass a 3D solid to `s3d.at(solid, x=..., y=..., z=...)`, and anchor joints on the stationary parent solid with `s3d.joint(name, moving, on=s3d.bbox(static_parent_solid, '+X-Z'), axis='Z', range=(0, 90))`.",
            "Extrude 2D profiles (`s3d.poly`, `s3d.rect`) into 3D solids with `s3d.extrude(name, profile, h)` before applying `s3d.chamfer` or `s3d.at`.",
            "Carve linear channels, bowls, and openings with `s3d.cut(host, s3d.at(cutter_solid, ...))` or `s3d.shell(host, wall_t, open='+Z')`, and step adjacent surfaces by at least 4 mm so outer faces stay distinct.",
            "Keep the module concise (under 130 lines) so `def build():` returns cleanly.",
        ]
        err_bullets = "\n".join(f"  * Resolve diagnostic: {e}" for e in prior_errors[-3:])
        tips_bullets = "\n".join(f"  * {t}" for t in positive_rules)
        augmented_base = list(base_messages)
        augmented_base[-1] = {
            "role": "user",
            "content": (
                augmented_base[-1]["content"]
                + f"\n\nREQUIRED GEOMETRIC ADJUSTMENTS:\n{err_bullets}\n"
                + f"AFFIRMATIVE SAND3D PATTERNS:\n{tips_bullets}"
            ),
        }
        messages = augmented_base

    receipt = {
        "id": args.id,
        "prompt": args.prompt,
        "model": model_id,
        "adapter": adapter_path,
        "few_shot_ids": [s["id"] for s in shots],
        "program_path": str(prog_path),
        "glb_path": str(glb_path) if glb_path.exists() else None,
        "glb_sha256": sha256_file(glb_path) if glb_path.exists() else None,
        "check": last_check,
        "attempts": attempts,
    }
    receipt_path = receipt_dir / f"{args.id}.json"
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))
    return 0 if last_check.get("ok") else 1


def cmd_compile_check(args: argparse.Namespace) -> int:
    dims_mm = [float(x) for x in args.dims.split(",") if x.strip()] if args.dims else None
    joints = [x.strip() for x in args.joints.split(",") if x.strip()] if args.joints else None
    res = run_compile_check(Path(args.program), Path(args.out), dims_mm=dims_mm, joints=joints, dims_tol_mm=args.dims_tol_mm)
    print(json.dumps(res, indent=2))
    return 0 if res.get("ok") else 1


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("doctor", help="Check MLX GPU, sand3d compiler, corpus, and LoRA readiness")

    bp = sub.add_parser("build-dataset", help="Build MLX LoRA JSONL dataset from CubicWave + Sandflow HF")
    bp.add_argument("--hf-articraft", type=int, default=30, help="High-score Sandflow/sand3d-articraft rows to include")
    bp.add_argument("--hf-cad", type=int, default=30, help="High-score Sandflow/sand3d-cad rows to include")
    bp.add_argument("--no-work-orders", dest="work_orders", action="store_false", help="Skip work-order brief + terse-prompt rows")
    bp.add_argument("--hf-simready", type=int, default=0, help="High-score Sandflow/sand3d-simready rows to include")
    bp.add_argument("--max-chars", type=int, default=3200, help="Max source length per program")
    bp.add_argument("--full-system", action="store_true", help="Embed full 1.1k-tok system prompt in every SFT row")
    bp.add_argument("--seed", type=int, default=42)

    tp = sub.add_parser("train-lora", help="Fine-tune a local MLX LoRA adapter on sand3d programs")
    tp.add_argument("--model", default="abliterated-4b", help="Preset name or HF repo id")
    tp.add_argument("--iters", type=int, default=50)
    tp.add_argument("--rank", type=int, default=8)
    tp.add_argument("--num-layers", type=int, default=4)
    tp.add_argument("--batch-size", type=int, default=1)
    tp.add_argument("--lr", type=float, default=1e-4)
    tp.add_argument("--max-seq-length", type=int, default=1024)

    cp = sub.add_parser("compile-check", help="Compile a sand3d .py file to KHR .glb and run Khronos + wafer gates")
    cp.add_argument("program", help="Path to sand3d .py module")
    cp.add_argument("--out", required=True, help="Output .glb path")
    cp.add_argument("--dims", default="", help="Optional target dims mm, e.g. 420,420,1350")
    cp.add_argument("--joints", default="", help="Optional comma-separated joint names")
    cp.add_argument("--dims-tol-mm", type=float, default=2.0)

    gp = sub.add_parser("generate", help="Generate, self-repair, compile, and Khronos-validate a sand3d .glb")
    gp.add_argument("--id", required=True, help="Piece identifier slug")
    gp.add_argument("--prompt", required=True, help="Plain geometry/mechanism description")
    gp.add_argument("--dims", default="", help="Optional target bbox dims mm, e.g. 420,420,1350")
    gp.add_argument("--joints", default="", help="Optional comma-separated required joint names")
    gp.add_argument("--dims-tol-mm", type=float, default=2.0)
    gp.add_argument("--model", default="abliterated-4b", help="Preset (abliterated-4b, glb-coder-4b, coder-7b) or HF repo")
    gp.add_argument("--adapter", default="", help="Override MLX LoRA adapter directory")
    gp.add_argument("--no-adapter", action="store_true", help="Run base/preset model without LoRA adapter")
    gp.add_argument("--shots", type=int, default=2, help="Number of local CubicWave few-shot examples")
    gp.add_argument("--retries", type=int, default=3, help="Compiler-feedback repair retries")
    gp.add_argument("--max-tokens", type=int, default=2600)
    gp.add_argument("--temp", type=float, default=0.20)
    gp.add_argument("--rep-penalty", type=float, default=1.0, help="Repetition penalty (keep 1.0 for Python code; >1 mutates identifiers)")
    gp.add_argument("--api-base", default="", help="OpenAI-compatible LAN server URL (e.g. http://<WIN_IP>:11434/v1 for RTX 4070S Ollama/llama-server)")
    gp.add_argument("--api-key", default="ollama", help="API key for --api-base (default: ollama)")
    gp.add_argument("--no-think", action="store_true", help="Disable Qwen3.5 <think> reasoning block")
    gp.add_argument("--fresh-retries", action="store_true", help="Each retry resamples from the clean prompt (best-of-N) instead of a repair turn")
    gp.add_argument("--sft-system", action="store_true", help="Use the short training-time system prompt (match fine-tuned models)")
    gp.add_argument("--out-dir", default="", help="Output directory (default out_sand3d_hf/)")

    return ap


def main() -> int:
    args = build_parser().parse_args()
    dispatch = {
        "doctor": cmd_doctor,
        "build-dataset": cmd_build_dataset,
        "train-lora": cmd_train_lora,
        "compile-check": cmd_compile_check,
        "generate": cmd_generate,
    }
    return dispatch[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
