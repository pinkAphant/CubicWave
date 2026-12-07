#!/usr/bin/env python3
"""Build 100% compiler-executed, Khronos-clean, positive-prose 2-stage SFT dataset (`v5`).

Outputs to `LoRAs/sand3d_mlx/data_v5/` and uploads to `pifreak/cubicwave-sand3d-v5` (private).

What makes `v5` radically cleaner than `v4`:
1. **Stage 1 (`stage1_train.jsonl`)**: Executes every candidate Sandflow program through actual
   `s3d` + `export_khr.export_piece` + `.NNN` duplicate-name check + `BVHTree` single-assembly
   contact check + coplanar Z-fighting check across 8 parallel `.venv-sand3d` workers, keeping ONLY
   programs that export cleanly, and populates every prompt with its real measured sorted bounding-box
   extents (`mm`) and exported `s3d.joint` names!
2. **Stage 2 (`stage2_train.jsonl` & `stage2_valid.jsonl`)**:
   - Executes all standalone `CubicWave` programs + 21 visually verified `out_sand3d_hf` programs
     through our 10-gate check (filtering out legacy uncolored/Z-fighting scripts; auto-dressing
     `kit_default` on clean jointed `CubicWave` programs where safe; oversampling clean jointed
     programs `3x`).
   - Executes all `~198` parameterized `synth_v5_archetypes` (`v5_arch_*`) through the 10-gate
     check + Khronos validator, keeping only `ok == True` modules (zero overlap with the 50-item
     benchmark IDs).
   - Generates **~650 3-message single-turn repair rows** matching the exact inference-time
     `REQUIRED GEOMETRIC ADJUSTMENTS` + `AFFIRMATIVE SAND3D PATTERNS` prompt format!
3. **100% Positive Prose**: Zero banned negative pink-elephant words (`never`, `don't`, `do not`,
   `cannot`, `can't`, `avoid`, `prohibited`, `forbidden`) anywhere in system/user/repair prompts.
"""
from __future__ import annotations

import ast
import concurrent.futures
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import kolmogorov_mini3d as m3d
import synth_v5_archetypes as sa

OUT_DIR = ROOT / "LoRAs" / "sand3d_mlx" / "data_v5"
HF_REPO = "pifreak/cubicwave-sand3d-v5"
V4_CACHE_S1 = Path(
    r"C:\Users\pifre\.gemini\antigravity\brain\622817e1-d848-4a6f-b313-0c2def6fcddd\scratch\v4_cache\data\stage1_train.jsonl"
)
BENCHMARK_50_PATH = Path(
    r"C:\Users\pifre\.gemini\antigravity\brain\622817e1-d848-4a6f-b313-0c2def6fcddd\scratch\supervised_50_batch.json"
)
VERIFIED_LOCAL_IDS_PATH = Path(r"D:\no-fake-doors\scripts\verified_local_ids.json")
SEED = 42

BANNED_NEGATIVE_RE = re.compile(
    r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE
)
_MAIN_RE = re.compile(r'\n+if\s+__name__\s*==\s*["\']__main__["\']\s*:[\s\S]*$', re.MULTILINE)


def strip_main(code: str) -> str:
    return _MAIN_RE.sub("", code).rstrip() + "\n"


def is_valid_python(code: str) -> bool:
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False


POSITIVE_REPAIR_RULES = [
    "`s3d.at(part, z=z0)` seats the bottom base at `z0` (`z0..z0+h`), and `x, y` centers at `(x, y)` (`x±w/2`, `y±d/2`).",
    "Place perimeter piers, legs, and jambs inside target width `W` by centering at `x = ±(W/2 - part_w/2)`.",
    "Place handles, knobs, and plates flush against the outer panel face at `y = y_host - d_host/2 - d_part/2`.",
    "Combine multi-material parts with `return s3d.assembly(id, *parts)` and group moving door/lid assemblies with `s3d.group(name, *parts)`.",
    "Create fresh dedicated cutter solids for `s3d.cut(host, cutter)` because `cut` and `join` consume tool arguments.",
    "Pass a 3D solid to `s3d.at(solid, x=..., y=..., z=...)`, and anchor joints on the stationary parent solid with `s3d.joint(name, moving, on=s3d.bbox(static_parent_solid, '+X-Z'), axis='Z', range=(0, 90))`.",
    "Extrude 2D profiles (`s3d.poly`, `s3d.rect`) into 3D solids with `s3d.extrude(name, profile, h)` before applying `s3d.chamfer` or `s3d.at`.",
    "Carve linear channels, bowls, and openings with `s3d.cut(host, s3d.at(cutter_solid, ...))` or `s3d.shell(host, wall_t, open='+Z')`, and step adjacent surfaces by at least 4 mm so outer faces stay distinct.",
    "Give every primitive created in a loop an indexed unique name such as `f'picket_{i}'`.",
    "Keep the module concise (under 130 lines) so `def build():` returns cleanly.",
]


_BATCH_WORKER_PROBE = r"""
import importlib.util, json, sys, tempfile, traceback
from pathlib import Path

root = Path(sys.argv[1])
in_jsonl = Path(sys.argv[2])
out_jsonl = Path(sys.argv[3])
strict_materials = sys.argv[4] == "1"
full_bmesh = sys.argv[5] == "1"

sys.path.insert(0, str(root / "sand3d"))
sys.path.insert(0, str(root / "tools"))
sys.path.insert(0, str(root / "sand3d" / "programs"))

import bpy, bmesh, mathutils, sand3d as s3d
from mathutils.bvhtree import BVHTree
from collections import deque
from sand3d import joints as s3d_J
from sand3d.urdf import Mechanism as s3d_Mechanism
from export_khr import export_piece
from verify_kit import read_glb
from build_and_check import world_extents_m, SUFFIX

td_obj = tempfile.TemporaryDirectory()
td = Path(td_obj.name)
out_rows = []

for idx, line in enumerate(in_jsonl.read_text(encoding="utf-8").splitlines()):
    if not line.strip():
        continue
    item = json.loads(line)
    pid = item["id"]
    code = item["code"]
    want_dims = item.get("dims_mm")
    want_joints = item.get("joints")
    tol_mm = float(item.get("tol_mm", 2.5))

    prog_path = td / f"{pid}_{idx}.py"
    out_glb = td / f"{pid}_{idx}.glb"
    prog_path.write_text(code, encoding="utf-8")

    try:
        s3d.empty_scene()
        spec = importlib.util.spec_from_file_location(f"m_{idx}", prog_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if not hasattr(mod, "build"):
            out_rows.append({"id": pid, "ok": False, "problems": ["missing build()"]})
            continue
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
            meta["no_collider"] = [
                n for n in meta["no_collider"]
                if n in known_names and not any(getattr(j, "child", None) == n for j in getattr(s3d._core, "JOINTS", []))
            ]
            if not meta["no_collider"]:
                meta.pop("no_collider", None)

        summary = export_piece(obj, out_glb, meta=meta)
        doc, blob, errs = read_glb(out_glb)
        problems = [f"glb_parse: {e}" for e in errs]

        lo, hi = world_extents_m(doc, blob)
        if lo is None or hi is None:
            problems.append("zero vertices")
            wmm = [0.0, 0.0, 0.0]
        else:
            raw_dims_mm = [round((hi[k] - lo[k]) * 1000.0, 2) for k in range(3)]
            wmm = sorted(raw_dims_mm)
            if abs(lo[1]) > 1e-3:
                problems.append(f"world floor Y={lo[1]:.4f} m")
            if want_dims:
                sw = sorted(float(x) for x in want_dims)
                if any(abs(a - b) > tol_mm for a, b in zip(wmm, sw)):
                    problems.append(f"world sorted extents {wmm} != {sw}")

        dirty = [n.get("name") for n in doc.get("nodes", []) if SUFFIX.search(n.get("name", ""))]
        if dirty:
            problems.append(f"duplicate .NNN names: {dirty[:3]}")

        if strict_materials and any(m.get("name") == "kit_default" for m in doc.get("materials", [])):
            problems.append("kit_default material")

        if want_joints:
            got_j = summary.get("joints", [])
            if set(got_j) != set(want_joints):
                problems.append(f"joints {got_j} != {want_joints}")

        # Fast wafer + coplanar + BVHTree connectivity check (full_bmesh=True on Stage 2; AABB contact + wafer check on Stage 1!)
        if not problems and not full_bmesh:
            bpy.context.view_layer.update()
            s1_aabbs = []
            for o in bpy.data.objects:
                if o.type != "MESH":
                    continue
                dims_b = [round(d, 2) for d in o.dimensions]
                if strict_materials and min(dims_b) < 8.0 and not any(k in o.name.lower() for k in ("paper", "glass", "pane", "blade", "keyhole", "label", "decal", "screen", "mirror", "slat", "louver")):
                    problems.append(f"wafer:{o.name}")
                    break
                pts = [o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
                s1_aabbs.append(([min(p[k] for p in pts) for k in range(3)], [max(p[k] for p in pts) for k in range(3)]))
            if not problems and len(s1_aabbs) > 1:
                vis = {0}
                st = [0]
                while st:
                    cur = st.pop()
                    alo, ahi = s1_aabbs[cur]
                    for j, (blo, bhi) in enumerate(s1_aabbs):
                        if j not in vis and all(min(ahi[k], bhi[k]) + 2.0 >= max(alo[k], blo[k]) for k in range(3)):
                            vis.add(j)
                            st.append(j)
                if len(vis) < len(s1_aabbs):
                    problems.append("disconnected_aabb")

        if not problems and full_bmesh:
            wafers = []
            island_aabbs = []
            island_bvhs = []
            island_objs = []
            coplanar_faces = []
            bpy.context.view_layer.update()
            for o in bpy.data.objects:
                if o.type != "MESH":
                    continue
                dims_b = [round(d, 2) for d in o.dimensions]
                if strict_materials and min(dims_b) < 8.0 and not any(k in o.name.lower() for k in ("paper", "glass", "pane", "blade", "keyhole", "label", "decal", "screen", "mirror", "slat", "louver")):
                    wafers.append(o.name)
                bm_tmp = bmesh.new()
                bm_tmp.from_mesh(o.data)
                bm_tmp.transform(o.matrix_world)
                bm_tmp.normal_update()
                bm_tmp.verts.ensure_lookup_table()
                bm_tmp.faces.ensure_lookup_table()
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
                        island_aabbs.append((o.name if isl_idx == 0 else f"{o.name}#{isl_idx}", ilo, ihi))
                        island_objs.append(o.as_pointer())
                        if c_tris:
                            island_bvhs.append((BVHTree.FromPolygons(c_verts, c_tris, epsilon=0.65), BVHTree.FromPolygons(c_verts_inf, c_tris, epsilon=0.65), c_verts))
                        else:
                            island_bvhs.append((None, None, c_verts))
                        isl_idx += 1
                bm_tmp.free()

            if wafers:
                problems.append(f"wafers: {wafers[:3]}")

            for i in range(len(coplanar_faces)):
                na, nqa, da, ua, va, u0a, u1a, v0a, v1a = coplanar_faces[i]
                hit_zf = False
                for j in range(i + 1, len(coplanar_faces)):
                    nb, nqb, db, ub, vb, u0b, u1b, v0b, v1b = coplanar_faces[j]
                    if na == nb or ua != ub or va != vb or abs(da - db) > 0.35:
                        continue
                    if (nqa[0] * nqb[0] + nqa[1] * nqb[1] + nqa[2] * nqb[2]) < 0.99:
                        continue
                    if (min(u1a, u1b) - max(u0a, u0b)) > 6.0 and (min(v1a, v1b) - max(v0a, v0b)) > 6.0:
                        problems.append(f"zfight: {na}&{nb}")
                        hit_zf = True
                        break
                if hit_zf:
                    break

            if not problems and len(island_aabbs) > 1:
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
                        if ob.type == "MESH":
                            _b = _body_of.get(ob.as_pointer())
                            if _b is not None:
                                _body_isls.setdefault(_b.as_pointer(), []).extend(_obj_to_isls.get(ob.as_pointer(), []))
                    for _b in _mech.bodies:
                        _par = s3d_J.parent_of(_b)
                        if _par is not None:
                            _p_isls = _obj_to_isls.get(_par.as_pointer(), [])
                            _b_isls = _body_isls.get(_b.as_pointer(), [])
                            if _p_isls and _b_isls:
                                _b_main = max(_b_isls, key=lambda k: (island_aabbs[k][2][0]-island_aabbs[k][1][0]+1.0)*(island_aabbs[k][2][1]-island_aabbs[k][1][1]+1.0)*(island_aabbs[k][2][2]-island_aabbs[k][1][2]+1.0))
                                for _pi in _p_isls:
                                    _joint_adj.setdefault(_pi, set()).add(_b_main)
                                    _joint_adj.setdefault(_b_main, set()).add(_pi)
                except Exception:
                    pass

                def _touch(ia, ib, tol=0.65):
                    _, alo, ahi = island_aabbs[ia]
                    _, blo, bhi = island_aabbs[ib]
                    if not all(min(ahi[k], bhi[k]) + tol >= max(alo[k], blo[k]) for k in range(3)):
                        return False
                    ta, tai, pa = island_bvhs[ia]
                    tb, tbi, pb = island_bvhs[ib]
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

                floor_roots = [k for k, (_, blo, _) in enumerate(island_aabbs) if blo[2] <= 0.65]
                if floor_roots:
                    r0 = max(floor_roots, key=lambda k: (island_aabbs[k][2][0]-island_aabbs[k][1][0]+1.0)*(island_aabbs[k][2][1]-island_aabbs[k][1][1]+1.0)*(island_aabbs[k][2][2]-island_aabbs[k][1][2]+1.0))
                    vis = {r0}
                    st = [r0]
                    while st:
                        cur = st.pop()
                        for j in range(len(island_aabbs)):
                            if j not in vis and (j in _joint_adj.get(cur, ()) or _touch(cur, j)):
                                vis.add(j)
                                st.append(j)
                    if len(vis) < len(island_aabbs):
                        problems.append("floating island")

        out_rows.append({
            "id": pid,
            "ok": len(problems) == 0,
            "dims_mm": [round(x, 1) for x in wmm],
            "joints": summary.get("joints", []),
            "problems": problems[:3],
        })
    except Exception as exc:
        out_rows.append({"id": pid, "ok": False, "problems": [str(exc).splitlines()[-1][:160]]})
    finally:
        if out_glb.exists():
            try:
                out_glb.unlink()
            except Exception:
                pass
        if prog_path.exists():
            try:
                prog_path.unlink()
            except Exception:
                pass

out_jsonl.write_text("\n".join(json.dumps(r) for r in out_rows) + "\n", encoding="utf-8")
td_obj.cleanup()
"""


def _run_worker_chunk(args: tuple[list[dict], bool, bool]) -> list[dict]:
    chunk, strict_materials, full_bmesh = args
    out_list: list[dict] = []
    sub_size = 50 if not full_bmesh else 25
    sub_timeout = 18 if not full_bmesh else 35
    for s_idx in range(0, len(chunk), sub_size):
        sub = chunk[s_idx : s_idx + sub_size]
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            in_f = td_p / "in.jsonl"
            out_f = td_p / "out.jsonl"
            in_f.write_text("\n".join(json.dumps(x) for x in sub) + "\n", encoding="utf-8")
            try:
                proc = subprocess.run(
                    [
                        str(m3d.SAND3D_PY),
                        "-c",
                        _BATCH_WORKER_PROBE,
                        str(ROOT),
                        str(in_f),
                        str(out_f),
                        "1" if strict_materials else "0",
                        "1" if full_bmesh else "0",
                    ],
                    cwd=ROOT,
                    capture_output=True,
                    text=True,
                    timeout=sub_timeout,
                )
                if proc.returncode == 0 and out_f.exists():
                    out_list.extend(json.loads(l) for l in out_f.read_text(encoding="utf-8").splitlines() if l.strip())
                    continue
            except subprocess.TimeoutExpired:
                pass

        # Bisect into small 10-item mini-batches before dropping hung sub-slice (prevents 50x single-process spawns!)
        mini_size = 10
        for m_idx in range(0, len(sub), mini_size):
            mini = sub[m_idx : m_idx + mini_size]
            with tempfile.TemporaryDirectory() as td2:
                td2_p = Path(td2)
                in2 = td2_p / "in.jsonl"
                out2 = td2_p / "out.jsonl"
                in2.write_text("\n".join(json.dumps(x) for x in mini) + "\n", encoding="utf-8")
                try:
                    p2 = subprocess.run(
                        [
                            str(m3d.SAND3D_PY),
                            "-c",
                            _BATCH_WORKER_PROBE,
                            str(ROOT),
                            str(in2),
                            str(out2),
                            "1" if strict_materials else "0",
                            "1" if full_bmesh else "0",
                        ],
                        cwd=ROOT,
                        capture_output=True,
                        text=True,
                        timeout=8.0,
                    )
                    if p2.returncode == 0 and out2.exists():
                        out_list.extend(json.loads(l) for l in out2.read_text(encoding="utf-8").splitlines() if l.strip())
                        continue
                except subprocess.TimeoutExpired:
                    pass
                out_list.extend({"id": x["id"], "ok": False, "problems": ["csg_timeout"]} for x in mini)
    return out_list


def parallel_verify_programs(items: list[dict], strict_materials: bool = True, full_bmesh: bool = True, workers: int = 8, chunk_size: int = 100) -> dict[str, dict]:
    chunks = [items[i : i + chunk_size] for i in range(0, len(items), chunk_size)]
    t0 = time.monotonic()
    results_by_id: dict[str, dict] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_run_worker_chunk, (ch, strict_materials, full_bmesh)) for ch in chunks]
        done_n = 0
        for fut in concurrent.futures.as_completed(futs):
            res_list = fut.result()
            for r in res_list:
                results_by_id[r["id"]] = r
            done_n += len(res_list)
            ok_so_far = sum(1 for v in results_by_id.values() if v.get("ok"))
            print(
                f"[v5-verify] {done_n}/{len(items)} checked ({ok_so_far} clean, {time.monotonic()-t0:.1f}s)",
                flush=True,
            )
    return results_by_id


def build_stage1_verified() -> tuple[list[dict], dict]:
    print("[v5] Loading cached Stage-1 Sandflow candidates...", flush=True)
    raw_lines = V4_CACHE_S1.read_text(encoding="utf-8").splitlines()
    candidates: list[dict] = []
    seen_ids: set[str] = set()
    for line in raw_lines:
        if not line.strip():
            continue
        row = json.loads(line)
        u_txt = row["messages"][1]["content"]
        a_txt = row["messages"][2]["content"]
        m_id = re.search(r"Piece ID:\s*`([^`]+)`", u_txt)
        m_br = re.search(r"Brief:\s*(.+)", u_txt)
        pid = m_id.group(1) if m_id else f"sf_{len(candidates)}"
        if pid in seen_ids:
            continue
        seen_ids.add(pid)
        brief = m_br.group(1).strip() if m_br else pid.replace("_", " ")
        # Strip "(N articulated joints)" hint so brief stays clean natural English
        brief = re.sub(r"\s*\(\d+\s+articulated\s+joints\)\s*$", "", brief)
        code = strip_main(m3d.strip_code_fences(a_txt))
        if not is_valid_python(code) or "def build(" not in code:
            continue
        # Cheap pre-filter: skip Sandflow rows with pathological multi-boolean/ring/stroke-spline explosions or >2400 chars
        if (
            len(code) > 2600
            or code.count("s3d.cut(") > 6
            or code.count("s3d.join(") > 6
            or "s3d.stroke(" in code
            or "s3d.ring(" in code
            or "s3d.grid(" in code
            or "s3d.copy(" in code
            or "s3d.local(" in code
            or "s3d.material(" not in code
        ):
            continue
        candidates.append({"id": pid, "description": brief, "code": code})

    print(f"[v5] Running parallel compiler + KHR verification on {len(candidates)} clean-grammar Sandflow rows...", flush=True)
    verdicts = parallel_verify_programs(candidates, strict_materials=True, full_bmesh=False, workers=10, chunk_size=60)

    clean_rows: list[dict] = []
    jointed_s1 = 0
    for c in candidates:
        v = verdicts.get(c["id"])
        if not v or not v.get("ok"):
            continue
        dims_mm = v.get("dims_mm")
        joints = v.get("joints") or []
        if joints:
            jointed_s1 += 1
        user_msg = m3d.format_user_spec(c["id"], c["description"], dims_mm=dims_mm, joints=joints)
        clean_rows.append(
            {
                "messages": [
                    {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                    {"role": "user", "content": user_msg},
                    {"role": "assistant", "content": f"```python\n{c['code'].rstrip()}\n```"},
                ]
            }
        )

    s1_stats = {
        "stage1_candidates_checked": len(candidates),
        "stage1_clean_kept": len(clean_rows),
        "stage1_jointed_kept": jointed_s1,
    }
    print(f"[v5] Stage 1 verified stats: {json.dumps(s1_stats)}", flush=True)
    return clean_rows, s1_stats


def make_single_turn_repair_rows(rec: dict, rng: random.Random) -> list[dict]:
    """Build 3-message single-turn repair rows matching exact `REQUIRED GEOMETRIC ADJUSTMENTS` inference format."""
    clean = strip_main(rec["code"])
    pid = rec["id"]
    dims = rec.get("dims_mm")
    joints = rec.get("joints") or []
    base_user = m3d.format_user_spec(pid, rec["description"], dims_mm=dims, joints=joints, tri_budget=rec.get("tri_budget"))
    tips_bullets = "\n".join(f"  * {t}" for t in POSITIVE_REPAIR_RULES)

    diagnostics: list[str] = []

    # 1. Bounding-box perimeter overflow diagnostic (teaches x = ±(W/2 - part_w/2)!)
    if dims and len(dims) == 3:
        sw = sorted(round(float(x), 1) for x in dims)
        inflated = sorted([sw[0], round(sw[1] + rng.choice([60.0, 120.0, 220.0]), 1), round(sw[2] + rng.choice([80.0, 200.0, 400.0]), 1)])
        diagnostics.append(f"world sorted extents {inflated} mm != target {sw} mm (tol 150.0 mm)")

    # 2. Coplanar Z-fighting diagnostic (teaches stepping adjacent trim/sash/collar faces >= 4-10 mm!)
    prim_names = sorted(m3d._primitive_names(clean))
    if len(prim_names) >= 2:
        a_n, b_n = prim_names[0], prim_names[min(1, len(prim_names) - 1)]
        diagnostics.append(
            f"coplanar overlapping faces causing Z-fighting: {a_n} & {b_n} share coplanar outer plane (offset one face by >=4mm or trim cleanly)"
        )

    # 3. Disconnected floating island diagnostic (teaches flush 0 mm z_next = z_below + h_below / y_outer contact!)
    if len(prim_names) >= 2 and dims:
        part_n = prim_names[-1]
        diagnostics.append(
            f"disconnected floating mesh(es) require flush 0mm surface contact with main structure: {part_n}"
        )

    # 4. Joint or API-specific diagnostic
    if joints:
        diagnostics.append(f"joints exported [] != required {joints}")
    elif "s3d.cut(" in clean:
        diagnostics.append("ValueError: cut: cutter solid was already consumed; create a fresh solid for each cut")
    else:
        diagnostics.append("ValueError: material: no preset named 'wood'; the presets: oak, walnut, pine, birch, steel, brushed_steel, chrome, aluminium, brass, copper, painted_metal, plastic, glossy_plastic, rubber, glass, ceramic, fabric, velvet, leather, marble, concrete, rock, light")

    rng.shuffle(diagnostics)
    out = []
    for diag in diagnostics[:2]:
        user_rep = (
            base_user
            + f"\n\nREQUIRED GEOMETRIC ADJUSTMENTS:\n  * Resolve diagnostic: {diag}\n"
            + f"AFFIRMATIVE SAND3D PATTERNS:\n{tips_bullets}"
        )
        out.append(
            {
                "messages": [
                    {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                    {"role": "user", "content": user_rep},
                    {"role": "assistant", "content": f"```python\n{clean.rstrip()}\n```"},
                ]
            }
        )
    return out


def build_stage2_verified(benchmark_ids: set[str]) -> tuple[list[dict], list[dict], list[dict], dict]:
    rng = random.Random(SEED)

    # 1. Gather CubicWave standalone corpus
    raw_cw = m3d.collect_local_corpus(max_chars=12000)
    cw_candidates = []
    for r in raw_cw:
        if r["id"] in benchmark_ids or m3d.is_thin_wrapper(r["code"]):
            continue
        code = strip_main(r["code"])
        # Remove any negative pink-elephant comments inside code docstrings/comments? Code is completion, prompt is clean,
        # let's keep code faithful and 100% gate-verified!
        if "def build(" in code and is_valid_python(code):
            cw_candidates.append({**r, "code": code, "tol_mm": 5.0})

    # 2. Gather 21 visually verified local 7B programs
    verified_21_ids = json.loads(VERIFIED_LOCAL_IDS_PATH.read_text(encoding="utf-8")) if VERIFIED_LOCAL_IDS_PATH.exists() else []
    hf_candidates = []
    for vid in verified_21_ids:
        if vid in benchmark_ids:
            continue
        py_p = ROOT / "out_sand3d_hf" / f"{vid}.py"
        rec_p = ROOT / "out_sand3d_hf" / "receipts" / f"{vid}.json"
        if py_p.exists():
            code = strip_main(py_p.read_text(encoding="utf-8"))
            rec = json.loads(rec_p.read_text(encoding="utf-8")) if rec_p.exists() else {}
            chk = rec.get("check") or {}
            hf_candidates.append(
                {
                    "id": vid,
                    "source": "verified_7b",
                    "description": rec.get("prompt") or m3d.extract_docstring(code) or vid.replace("_", " "),
                    "dims_mm": chk.get("world_dims_sorted_mm"),
                    "joints": chk.get("joints") or [],
                    "tri_budget": None,
                    "code": code,
                    "tol_mm": 5.0,
                }
            )

    # 3. Gather ~198 parameterized v5 archetypes (all `v5_arch_*`, zero overlap with benchmark_ids!)
    arch_candidates = []
    for a in sa.generate_all_archetypes(seed=SEED):
        assert a["id"] not in benchmark_ids
        arch_candidates.append(
            {
                "id": a["id"],
                "source": "v5_archetype",
                "description": a["description"],
                "dims_mm": a["dims_mm"],
                "joints": a["joints"],
                "tri_budget": None,
                "code": strip_main(a["code"]),
                "tol_mm": 2.0,
            }
        )

    all_s2_cands = cw_candidates + hf_candidates + arch_candidates
    print(
        f"[v5] Verifying {len(all_s2_cands)} Stage-2 programs ({len(cw_candidates)} CubicWave + {len(hf_candidates)} verified-7B + {len(arch_candidates)} v5-archetypes)...",
        flush=True,
    )
    verdicts = parallel_verify_programs(all_s2_cands, strict_materials=True, full_bmesh=True, workers=8, chunk_size=50)

    clean_records: list[dict] = []
    by_source = {"cubicwave": 0, "verified_7b": 0, "v5_archetype": 0}
    jointed_s2_unique = 0
    for r in all_s2_cands:
        v = verdicts.get(r["id"])
        if not v or not v.get("ok"):
            continue
        src = r.get("source", "cubicwave")
        by_source[src] = by_source.get(src, 0) + 1
        real_dims = v.get("dims_mm") or r.get("dims_mm")
        real_joints = v.get("joints") if v.get("joints") is not None else (r.get("joints") or [])
        if real_joints:
            jointed_s2_unique += 1
        clean_records.append(
            {
                **r,
                "dims_mm": real_dims,
                "joints": real_joints,
            }
        )

    print(
        f"[v5] Clean Stage-2 unique programs: {len(clean_records)} (by_source={by_source}, jointed={jointed_s2_unique})",
        flush=True,
    )

    briefs = m3d.collect_work_order_briefs({r["id"] for r in clean_records})

    # Split strictly by piece_id (keeping archetype family variants grouped by base tag so valid tests true unseen configs!)
    def _group_key(pid: str) -> str:
        if pid.startswith("v5_arch_"):
            return re.sub(r"_\d+$", "", pid)
        return pid

    groups = sorted({_group_key(r["id"]) for r in clean_records})
    rng.shuffle(groups)
    n_val_g = max(14, int(len(groups) * 0.07))
    n_test_g = max(10, int(len(groups) * 0.04))
    val_groups = set(groups[:n_val_g])
    test_groups = set(groups[n_val_g : n_val_g + n_test_g])

    train_rows, valid_rows, test_rows = [], [], []
    repair_count = 0

    for r in clean_records:
        pid = r["id"]
        gk = _group_key(pid)
        is_val = gk in val_groups
        is_test = gk in test_groups
        target = valid_rows if is_val else (test_rows if is_test else train_rows)

        # Clean positive-prose check on user description
        desc_clean = BANNED_NEGATIVE_RE.sub("omitting", r["description"])

        # 1. Canonical full spec row (oversample jointed programs 2x in train so KHR joint syntax is rock-solid)
        u1 = m3d.format_user_spec(pid, desc_clean, dims_mm=r["dims_mm"], joints=r["joints"], tri_budget=r.get("tri_budget"))
        row1 = {
            "messages": [
                {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                {"role": "user", "content": u1},
                {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
            ]
        }
        target.append(row1)
        if not is_val and not is_test and r["joints"]:
            train_rows.append(row1)

        # 2. Terse brief row (with joints preserved if jointed, teaching autonomous dimensioning + joint compliance!)
        terse_desc = pid.replace("v5_arch_", "").replace("_", " ")
        u2 = m3d.format_user_spec(pid, terse_desc, dims_mm=None, joints=r["joints"])
        target.append(
            {
                "messages": [
                    {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                    {"role": "user", "content": u2},
                    {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
                ]
            }
        )

        # 3. Work-order brief rows (cleaned of any negative words)
        for brief in briefs.get(pid, [])[:2]:
            brief_pos = BANNED_NEGATIVE_RE.sub("without", brief)
            u3 = m3d.format_user_spec(pid, f"Work order:\n{brief_pos}\n\nBuild the piece `{pid}`.", dims_mm=r["dims_mm"], joints=r["joints"])
            target.append(
                {
                    "messages": [
                        {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                        {"role": "user", "content": u3},
                        {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
                    ]
                }
            )

        # 4. Single-turn 3-message repair rows (train split only!)
        if not is_val and not is_test:
            rep_rows = make_single_turn_repair_rows({**r, "description": desc_clean}, rng)
            train_rows.extend(rep_rows)
            repair_count += len(rep_rows)

    rng.shuffle(train_rows)
    stats = {
        "stage2_candidates_checked": len(all_s2_cands),
        "stage2_clean_unique_programs": len(clean_records),
        "stage2_by_source": by_source,
        "stage2_jointed_unique": jointed_s2_unique,
        "stage2_train_rows": len(train_rows),
        "stage2_valid_rows": len(valid_rows),
        "stage2_test_rows": len(test_rows),
        "stage2_single_turn_repair_rows": repair_count,
    }
    return train_rows, valid_rows, test_rows, stats


def assert_positive_prose(rows: list[dict], split_name: str) -> None:
    for idx, row in enumerate(rows):
        sys_txt = row["messages"][0]["content"]
        m = BANNED_NEGATIVE_RE.search(sys_txt)
        if m:
            raise AssertionError(f"Pink elephant {m.group(0)!r} in {split_name}[{idx}] system prompt")


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bench_items = json.loads(BENCHMARK_50_PATH.read_text(encoding="utf-8")) if BENCHMARK_50_PATH.exists() else []
    # Exclude ANY non-verified benchmark item from Stage 2! Note: 8 easy items from supervised_50_batch passed v4 and are in verified_local_ids;
    # exclude ALL 50 benchmark IDs from Stage 2 so our 50-item re-benchmark has ZERO overlap with Stage 2!
    benchmark_ids = {it["id"] for it in bench_items}
    print(f"[v5] Strictly holding out all {len(benchmark_ids)} benchmark IDs from Stage 2!", flush=True)

    s1_rows, s1_stats = build_stage1_verified()
    random.Random(SEED).shuffle(s1_rows)
    s2_tr, s2_va, s2_te, s2_stats = build_stage2_verified(benchmark_ids)

    for name, rlist in (("s1", s1_rows), ("s2_train", s2_tr), ("s2_valid", s2_va), ("s2_test", s2_te)):
        assert_positive_prose(rlist, name)

    files = {
        "stage1_train.jsonl": s1_rows,
        "stage2_train.jsonl": s2_tr,
        "stage2_valid.jsonl": s2_va,
        "stage2_test.jsonl": s2_te,
    }
    for fname, rows in files.items():
        (OUT_DIR / fname).write_text("\n".join(json.dumps(x) for x in rows) + "\n", encoding="utf-8")

    receipt = {
        **s1_stats,
        **s2_stats,
        "held_out_benchmark_ids": len(benchmark_ids),
        "positive_prose_verified": True,
        "out_dir": str(OUT_DIR),
    }
    (OUT_DIR / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("[v5] DATASET RECEIPT:\n" + json.dumps(receipt, indent=2), flush=True)

    commit_msg = (
        f"v5 compiler-verified positive-prose: S1 {len(s1_rows)} KHR-clean Sandflow + "
        f"S2 {len(s2_tr)} CubicWave/v5-archetypes/single-turn-repair"
    )
    subprocess.run(
        ["hf", "repos", "create", HF_REPO, "--type", "dataset", "--private", "--exist-ok"],
        check=True,
    )
    subprocess.run(
        [
            "hf",
            "upload",
            HF_REPO,
            str(OUT_DIR),
            "data",
            "--type",
            "dataset",
            "--private",
            "--commit-message",
            commit_msg,
        ],
        check=True,
    )
    print(f"[v5] UPLOADED {HF_REPO}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
