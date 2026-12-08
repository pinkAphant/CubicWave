#!/usr/bin/env python3
"""Build compiler-verified, zero-slop, positive-prose 2-stage SFT + Dr.GRPO dataset (`data_v6`).

Outputs locally (`$0`, zero HF upload) to `LoRAs/sand3d_mlx/data_v6/`:
  - `stage1_train.jsonl`, `stage1_valid.jsonl`:
      100% real upstream Sandflow rows pulled directly from Hugging Face Parquet shards:
        * `Sandflow/sand3d-articraft` (real articulated mechanisms, `n_joints >= 1`, `f_score >= 0.90`)
        * `Sandflow/sand3d-simready` (jointed + high-`f_score` props)
        * `Sandflow/sand3d-automate` (real mechanical assemblies, `n_joints >= 1`)
        * `Sandflow/sand3d-nature` (stylized / low-poly / toy-like organic props, `semantic_score >= 0.90`, `triangles <= 4500`, Trap B ground-patch tagged)
      Trap A fixed via `inline_sand3d_ast.normalize_sandflow_entry(program, entry)` -> `def build():`
      keeping `s3d.local` / `s3d.transform` intact, verified via `sand3d.urdf.Mechanism(root).check()`
      + `s3d.export()` + `verify_kit.read_glb()` + real measured `dims_mm`, `joints`, `part_count`,
      `tri_count`, and `fill_ratio`.
  - `stage2_train.jsonl`, `stage2_valid.jsonl`, `stage2_test.jsonl`:
      100% real AST-inlined `CubicWave` single-piece programs (`c12_elevator_3x3` with all 15 joints
      including `1 mm` `*_lock` joints, `c12_hotel_*`, `c12_tower_*`, `c12_bridge_*`, `c12_bleacher_*`,
      `c12_rambler_*`, `c12_cobble_*`, `c12_fae_*`, `derby_*`, `gadget_*`, `skin_*`, etc.) + visually
      verified `out_sand3d_hf` pieces (strictly holding out all 50 benchmark IDs), verified through
      `export_khr.export_piece()` + `verify_kit.read_glb()`, plus single-turn positive-prose repair rows.
  - `grpo_prompts_v6.jsonl`:
      Ready-to-train Dr.GRPO prompt manifest carrying reference `part_count`, `tri_count`, `fill_ratio`,
      `dims_mm`, `joints`, and `tri_budget` for `tools/grpo_reward_v6.py`.
  - `receipt.json` & `samples_for_audit.json`:
      Full breakdown + 5 diverse real audit samples (zero synthetic box slop!).
"""
from __future__ import annotations

import ast
import concurrent.futures
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import inline_sand3d_ast as isa
import kolmogorov_mini3d as m3d

OUT_DIR = ROOT / "LoRAs" / "sand3d_mlx" / "data_v6"
BENCHMARK_50_PATH = Path(
    r"C:\Users\pifre\.gemini\antigravity\brain\622817e1-d848-4a6f-b313-0c2def6fcddd\scratch\supervised_50_batch.json"
)
VERIFIED_LOCAL_IDS_PATH = Path(r"D:\no-fake-doors\scripts\verified_local_ids.json")
SEED = 42

BANNED_NEGATIVE_RE = re.compile(
    r"\b(never|don't|do not|cannot|can't|avoid|prohibited|forbidden)\b", re.IGNORECASE
)
_MAIN_RE = re.compile(r'\n+if\s+__name__\s*==\s*["\']__main__["\']\s*:[\s\S]*$', re.MULTILINE)

POSITIVE_REPAIR_RULES = [
    "`s3d.at(part, z=z0)` seats the bottom base at `z0` (`z0..z0+h`), and `x, y` centers at `(x, y)` (`x+/-w/2`, `y+/-d/2`).",
    "Place perimeter piers, legs, and jambs inside target width `W` by centering at `x = +/-(W/2 - part_w/2)`.",
    "Place handles, knobs, and plates flush against the outer panel face at `y = y_host - d_host/2 - d_part/2`.",
    "Combine multi-material parts with `return s3d.assembly(id, *parts)` and group moving door/lid assemblies with `s3d.group(name, *parts)`.",
    "Create fresh dedicated cutter solids for `s3d.cut(host, cutter)` because `cut` and `join` consume tool arguments.",
    "Pass a 3D solid to `s3d.at(solid, x=..., y=..., z=...)`, and anchor joints on the stationary parent solid with `s3d.joint(name, moving, on=s3d.bbox(static_parent_solid, '+X-Z'), axis='Z', range=(0, 90))`.",
    "Extrude 2D profiles (`s3d.poly`, `s3d.rect`) into 3D solids with `s3d.extrude(name, profile, h)` before applying `s3d.chamfer` or `s3d.at`.",
    "Carve linear channels, bowls, and openings with `s3d.cut(host, s3d.at(cutter_solid, ...))` or `s3d.shell(host, wall_t, open='+Z')`, and step adjacent surfaces by at least 4 mm so outer faces stay distinct.",
    "Give every primitive created in a loop an indexed unique name such as `f'picket_{i}'`.",
    "Preserve compound enclosure colliders on enterable cabs by attaching individual wall panels via `1 mm` prismatic `*_lock` joints.",
]

SANDBOX_PARQUETS = {
    "articraft": [
        "https://huggingface.co/api/datasets/Sandflow/sand3d-articraft/parquet/default/train/0.parquet",
        "https://huggingface.co/api/datasets/Sandflow/sand3d-articraft/parquet/default/train/1.parquet",
    ],
    "simready": [
        "https://huggingface.co/api/datasets/Sandflow/sand3d-simready/parquet/default/train/0.parquet",
    ],
    "automate": [
        "https://huggingface.co/api/datasets/Sandflow/sand3d-automate/parquet/default/train/0.parquet",
    ],
    "nature": [
        "https://huggingface.co/api/datasets/Sandflow/sand3d-nature/parquet/default/train/0.parquet",
        "https://huggingface.co/api/datasets/Sandflow/sand3d-nature/parquet/default/train/1.parquet",
    ],
}


def sanitize_positive_prose(text: str) -> str:
    """Replace any negative pink-elephant phrasing in third-party briefs with clean affirmative prose."""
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


def strip_main(code: str) -> str:
    return _MAIN_RE.sub("", code).rstrip() + "\n"


def is_valid_python(code: str) -> bool:
    try:
        ast.parse(code)
        return True
    except SyntaxError:
        return False


def code_hash(code: str) -> str:
    return hashlib.sha256(code.strip().encode("utf-8")).hexdigest()[:16]


_BATCH_WORKER_V6 = r"""
import importlib.util, json, sys, tempfile
from pathlib import Path

root = Path(sys.argv[1])
in_jsonl = Path(sys.argv[2])
out_jsonl = Path(sys.argv[3])
mode = sys.argv[4]  # "stage1" (s3d.export + Mechanism) or "stage2" (export_khr)

sys.path.insert(0, str(root / "sand3d"))
sys.path.insert(0, str(root / "tools"))
sys.path.insert(0, str(root / "sand3d" / "programs"))

import bpy, bmesh, mathutils, sand3d as s3d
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
    prog_path = td / f"p_{idx}.py"
    out_glb = td / f"p_{idx}.glb"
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

        bpy.context.view_layer.update()
        root_ob = getattr(obj, "root", obj)
        mech = s3d_Mechanism(root_ob)
        mech.check()

        # Measure real mesh stats (part_count, tri_count, solid volume -> fill_ratio)
        mesh_objs = [o for o in bpy.data.objects if o.type == "MESH"]
        part_count = len(mesh_objs)
        tri_count = 0
        total_vol_mm3 = 0.0
        g_lo = [1e18, 1e18, 1e18]
        g_hi = [-1e18, -1e18, -1e18]
        for o in mesh_objs:
            bm = bmesh.new()
            bm.from_mesh(o.data)
            bm.transform(o.matrix_world)
            bmesh.ops.triangulate(bm, faces=bm.faces[:])
            tri_count += len(bm.faces)
            vol = abs(bm.calc_volume(signed=True))
            total_vol_mm3 += vol
            for v in bm.verts:
                for k in range(3):
                    if v.co[k] < g_lo[k]: g_lo[k] = v.co[k]
                    if v.co[k] > g_hi[k]: g_hi[k] = v.co[k]
            bm.free()

        if part_count == 0 or tri_count == 0 or g_lo[0] > g_hi[0]:
            out_rows.append({"id": pid, "ok": False, "problems": ["empty_mesh"]})
            continue

        spans = [max(g_hi[k] - g_lo[k], 1.0) for k in range(3)]
        bbox_vol = spans[0] * spans[1] * spans[2]
        fill_ratio = round(min(1.0, total_vol_mm3 / max(bbox_vol, 1.0)), 4)

        # Collect declared joint names from sand3d mechanism
        mech_joints = []
        for b in mech.bodies:
            for jd in s3d_J.joints_of(b):
                jn = jd.get("name")
                if jn:
                    mech_joints.append(jn)
        mech_joints = sorted(set(mech_joints))

        problems = []
        khr_clean = False
        exported_joints = mech_joints

        if mode == "stage2":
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
            exported_joints = summary.get("joints", [])
            khr_clean = True
            doc, blob, errs = read_glb(out_glb)
            problems.extend(f"glb_parse: {e}" for e in errs)
            lo, hi = world_extents_m(doc, blob)
            if lo is None or hi is None:
                problems.append("zero vertices")
                wmm = [0.0, 0.0, 0.0]
            else:
                wmm = sorted(round((hi[k] - lo[k]) * 1000.0, 2) for k in range(3))
                if abs(lo[1]) > 5e-3:
                    problems.append(f"world floor Y={lo[1]:.4f} m")
            dirty = [n.get("name") for n in doc.get("nodes", []) if SUFFIX.search(n.get("name", ""))]
            if dirty:
                problems.append(f"duplicate .NNN names: {dirty[:3]}")
            if any(m.get("name") == "kit_default" for m in doc.get("materials", [])):
                problems.append("kit_default material")
        else:
            # Stage 1: try export_khr first; if Sandflow uses group-root or multi-link joints,
            # verify cleanly with sand3d's own s3d.export() + Mechanism.check() + read_glb()!
            try:
                summary = export_piece(obj, out_glb)
                exported_joints = summary.get("joints", []) or mech_joints
                khr_clean = True
            except Exception:
                s3d.export(obj, str(out_glb))
                khr_clean = False
            doc, blob, errs = read_glb(out_glb)
            problems.extend(f"glb_parse: {e}" for e in errs)
            lo, hi = world_extents_m(doc, blob)
            if lo is None or hi is None:
                problems.append("zero vertices")
                wmm = [0.0, 0.0, 0.0]
            else:
                wmm = sorted(round((hi[k] - lo[k]) * 1000.0, 2) for k in range(3))
                if abs(lo[1]) > 15e-3:
                    problems.append(f"world floor Y={lo[1]:.4f} m")
            if tri_count > 12000:
                problems.append(f"high_tris:{tri_count}")

        out_rows.append({
            "id": pid,
            "ok": len(problems) == 0,
            "dims_mm": [round(x, 1) for x in wmm],
            "joints": exported_joints,
            "part_count": part_count,
            "tri_count": tri_count,
            "fill_ratio": fill_ratio,
            "khr_clean": khr_clean,
            "problems": problems[:3],
        })
    except Exception as exc:
        out_rows.append({"id": pid, "ok": False, "problems": [str(exc).splitlines()[-1][:140]]})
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


def _run_worker_batch(args: tuple[list[dict], str]) -> list[dict]:
    chunk, mode = args
    out_list: list[dict] = []
    sub_size = 24 if mode == "stage1" else 20
    sub_timeout = 38 if mode == "stage1" else 45
    for s_idx in range(0, len(chunk), sub_size):
        sub = chunk[s_idx : s_idx + sub_size]
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            in_f = td_p / "in.jsonl"
            out_f = td_p / "out.jsonl"
            in_f.write_text("\n".join(json.dumps(x) for x in sub) + "\n", encoding="utf-8")
            try:
                proc = subprocess.run(
                    [str(m3d.SAND3D_PY), "-c", _BATCH_WORKER_V6, str(ROOT), str(in_f), str(out_f), mode],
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

        # Bisect into 6-item mini-batches on timeout/crash so 1 slow CSG never drops 23 clean rows
        for m_idx in range(0, len(sub), 6):
            mini = sub[m_idx : m_idx + 6]
            with tempfile.TemporaryDirectory() as td2:
                td2_p = Path(td2)
                in2, out2 = td2_p / "in.jsonl", td2_p / "out.jsonl"
                in2.write_text("\n".join(json.dumps(x) for x in mini) + "\n", encoding="utf-8")
                try:
                    p2 = subprocess.run(
                        [str(m3d.SAND3D_PY), "-c", _BATCH_WORKER_V6, str(ROOT), str(in2), str(out2), mode],
                        cwd=ROOT,
                        capture_output=True,
                        text=True,
                        timeout=16.0,
                    )
                    if p2.returncode == 0 and out2.exists():
                        out_list.extend(json.loads(l) for l in out2.read_text(encoding="utf-8").splitlines() if l.strip())
                        continue
                except subprocess.TimeoutExpired:
                    pass
                out_list.extend({"id": x["id"], "ok": False, "problems": ["csg_timeout"]} for x in mini)
    return out_list


def parallel_verify(items: list[dict], mode: str, workers: int = 10, chunk_size: int = 48) -> dict[str, dict]:
    chunks = [items[i : i + chunk_size] for i in range(0, len(items), chunk_size)]
    t0 = time.monotonic()
    results: dict[str, dict] = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_run_worker_batch, (ch, mode)) for ch in chunks]
        done_n = 0
        for fut in concurrent.futures.as_completed(futs):
            res_list = fut.result()
            for r in res_list:
                results[r["id"]] = r
            done_n += len(res_list)
            ok_n = sum(1 for v in results.values() if v.get("ok"))
            print(f"[v6-{mode}] {done_n}/{len(items)} verified ({ok_n} ok, {time.monotonic()-t0:.1f}s)", flush=True)
    return results


def fetch_stage1_candidates() -> tuple[list[dict], dict]:
    """Pull real upstream Sandflow rows across all 4 repos via DuckDB column-pruned Parquet reads."""
    import duckdb

    os.environ.setdefault("HF_HOME", r"D:\AI\caches\huggingface")
    con = duckdb.connect()
    con.execute("INSTALL httpfs; LOAD httpfs;")

    candidates: list[dict] = []
    seen_hashes: set[str] = set()
    raw_pulled: Counter[str] = Counter()
    nature_ground_tagged = 0

    def _add(source: str, rid: str, family: str, entry: str, program: str, prompt_text: str) -> None:
        nonlocal nature_ground_tagged
        norm = isa.normalize_sandflow_entry(program, entry)
        if not norm or "def build(" not in norm or "s3d.material(" not in norm:
            return
        h = code_hash(norm)
        if h in seen_hashes:
            return
        seen_hashes.add(h)
        raw_pulled[source] += 1

        if source == "sand3d-nature":
            base_brief = prompt_text.strip() if prompt_text else f"{family} {entry.replace('_', ' ')}"
            brief, has_g = isa.detect_and_tag_nature_ground(base_brief, norm)
            if has_g:
                nature_ground_tagged += 1
        else:
            fam_clean = (family or "").replace("_", " ").replace("-", " ").strip()
            ent_clean = (entry or rid).replace("_", " ").strip()
            brief = f"{fam_clean}: {ent_clean}" if fam_clean and fam_clean.lower() not in ent_clean.lower() else ent_clean
            has_g = False

        brief = sanitize_positive_prose(brief)
        clean_id = re.sub(r"[^a-zA-Z0-9_]+", "_", f"{source.replace('sand3d-', 'sf_')}_{entry or rid}")[:56].strip("_")
        unique_id = f"{clean_id}_{h[:6]}"
        candidates.append(
            {
                "id": unique_id,
                "orig_id": rid,
                "source": source,
                "family": family or source,
                "description": brief,
                "has_nature_ground": has_g,
                "code": norm,
            }
        )

    # 1. Sandflow/sand3d-articraft (1,800 diverse articulated mechanisms across BOTH shards!)
    art_urls = ", ".join(f"'{u}'" for u in SANDBOX_PARQUETS["articraft"])
    print("[v6] Querying Sandflow/sand3d-articraft (2 shards)...", flush=True)
    rows = con.execute(
        f"""
        SELECT id, family, entry, program
        FROM read_parquet([{art_urls}])
        WHERE n_joints >= 1 AND f_score >= 0.90 AND length(program) BETWEEN 260 AND 5800
          AND entry IS NOT NULL
        USING SAMPLE 1800 ROWS (reservoir, {SEED})
        """
    ).fetchall()
    for rid, fam, entry, prog in rows:
        _add("sand3d-articraft", str(rid), str(fam or ""), str(entry or ""), str(prog), "")

    # 2. Sandflow/sand3d-simready (ALL jointed + 750 diverse high-f_score static props)
    sim_url = SANDBOX_PARQUETS["simready"][0]
    print("[v6] Querying Sandflow/sand3d-simready...", flush=True)
    rows_j = con.execute(
        f"""
        SELECT id, family, entry, program
        FROM read_parquet('{sim_url}')
        WHERE n_joints >= 1 AND length(program) BETWEEN 220 AND 5800 AND entry IS NOT NULL
        """
    ).fetchall()
    for rid, fam, entry, prog in rows_j:
        _add("sand3d-simready", str(rid), str(fam or ""), str(entry or ""), str(prog), "")

    rows_s = con.execute(
        f"""
        SELECT id, family, entry, program
        FROM read_parquet('{sim_url}')
        WHERE (n_joints IS NULL OR n_joints = 0) AND f_score >= 0.88
          AND length(program) BETWEEN 220 AND 5200 AND entry IS NOT NULL
        USING SAMPLE 750 ROWS (reservoir, {SEED})
        """
    ).fetchall()
    for rid, fam, entry, prog in rows_s:
        _add("sand3d-simready", str(rid), str(fam or ""), str(entry or ""), str(prog), "")

    # 3. Sandflow/sand3d-automate (ALL jointed mechanical assemblies <= 5800 chars; f_score is NULL on automate rows)
    aut_url = SANDBOX_PARQUETS["automate"][0]
    print("[v6] Querying Sandflow/sand3d-automate...", flush=True)
    rows_a = con.execute(
        f"""
        SELECT id, family, entry, program
        FROM read_parquet('{aut_url}')
        WHERE n_joints >= 1 AND COALESCE(f_score, 1.0) >= 0.85 AND length(program) BETWEEN 220 AND 5800
          AND entry IS NOT NULL
        """
    ).fetchall()
    for rid, fam, entry, prog in rows_a:
        _add("sand3d-automate", str(rid), str(fam or "mechanical_assembly"), str(entry or ""), str(prog), "")

    # 4. Sandflow/sand3d-nature (ALL stylized / low-poly high-score props <= 4500 tris across BOTH shards!)
    nat_urls = ", ".join(f"'{u}'" for u in SANDBOX_PARQUETS["nature"])
    print("[v6] Querying Sandflow/sand3d-nature (2 shards, stylized/low-poly <= 4500 tris)...", flush=True)
    rows_n = con.execute(
        f"""
        SELECT id, family, entry, program, prompt
        FROM read_parquet([{nat_urls}])
        WHERE style IN ('low-poly', 'stylized')
          AND semantic_score >= 0.90 AND triangles <= 4500
          AND length(program) BETWEEN 220 AND 6500 AND entry IS NOT NULL
        """
    ).fetchall()
    for rid, fam, entry, prog, pr in rows_n:
        _add("sand3d-nature", str(rid), str(fam or "nature"), str(entry or ""), str(prog), str(pr or ""))

    print(
        f"[v6] Pulled {len(candidates)} unique normalized Sandflow Stage-1 candidates: {dict(raw_pulled)} "
        f"(nature_ground_tagged={nature_ground_tagged})",
        flush=True,
    )
    return candidates, {"pulled_by_repo": dict(raw_pulled), "nature_ground_tagged_candidates": nature_ground_tagged}


def build_stage1() -> tuple[list[dict], list[dict], list[dict], dict, list[dict]]:
    candidates, pull_meta = fetch_stage1_candidates()
    verdicts = parallel_verify(candidates, mode="stage1", workers=10, chunk_size=48)

    rng = random.Random(SEED)
    verified_recs: list[dict] = []
    by_repo: Counter[str] = Counter()
    jointed_by_repo: Counter[str] = Counter()
    khr_clean_n = 0
    nature_ground_kept = 0
    local_idiom_kept = 0

    for c in candidates:
        v = verdicts.get(c["id"])
        if not v or not v.get("ok"):
            continue
        src = c["source"]
        by_repo[src] += 1
        joints = v.get("joints") or []
        if joints:
            jointed_by_repo[src] += 1
        if v.get("khr_clean"):
            khr_clean_n += 1
        if c.get("has_nature_ground"):
            nature_ground_kept += 1
        if "s3d.local(" in c["code"]:
            local_idiom_kept += 1
        verified_recs.append(
            {
                **c,
                "dims_mm": v["dims_mm"],
                "joints": joints,
                "part_count": v["part_count"],
                "tri_count": v["tri_count"],
                "fill_ratio": v["fill_ratio"],
                "khr_clean": v["khr_clean"],
            }
        )

    rng.shuffle(verified_recs)
    n_val = max(80, int(len(verified_recs) * 0.05))
    val_recs = verified_recs[:n_val]
    trn_recs = verified_recs[n_val:]

    def _to_row(r: dict) -> dict:
        u_msg = m3d.format_user_spec(r["id"], r["description"], dims_mm=r["dims_mm"], joints=r["joints"])
        return {
            "messages": [
                {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                {"role": "user", "content": u_msg},
                {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
            ]
        }

    s1_train = [_to_row(r) for r in trn_recs]
    s1_valid = [_to_row(r) for r in val_recs]

    # Pick diverse Stage-1 GRPO reference prompts (prioritizing khr_clean articulated + nature + simready)
    s1_grpo = []
    for r in trn_recs:
        if r["khr_clean"] or r["source"] == "sand3d-nature":
            s1_grpo.append(
                {
                    "id": r["id"],
                    "source": r["source"],
                    "prompt": r["description"],
                    "dims_mm": r["dims_mm"],
                    "joints": r["joints"],
                    "tri_budget": max(1200, int(r["tri_count"] * 1.35)),
                    "ref_part_count": r["part_count"],
                    "ref_tris": r["tri_count"],
                    "ref_fill_ratio": r["fill_ratio"],
                }
            )
    s1_grpo = s1_grpo[:400]

    stats = {
        **pull_meta,
        "stage1_candidates_checked": len(candidates),
        "stage1_clean_kept": len(verified_recs),
        "stage1_train_rows": len(s1_train),
        "stage1_valid_rows": len(s1_valid),
        "stage1_kept_by_repo": dict(by_repo),
        "stage1_jointed_kept": sum(jointed_by_repo.values()),
        "stage1_jointed_by_repo": dict(jointed_by_repo),
        "stage1_khr_clean": khr_clean_n,
        "stage1_with_s3d_local": local_idiom_kept,
        "stage1_nature_ground_tagged_kept": nature_ground_kept,
    }
    return s1_train, s1_valid, s1_grpo, stats, verified_recs


def make_single_turn_repair_rows(rec: dict, rng: random.Random) -> list[dict]:
    clean = strip_main(rec["code"])
    pid = rec["id"]
    dims = rec.get("dims_mm")
    joints = rec.get("joints") or []
    base_user = m3d.format_user_spec(
        pid, rec["description"], dims_mm=dims, joints=joints, tri_budget=rec.get("tri_budget")
    )
    tips_bullets = "\n".join(f"  * {t}" for t in POSITIVE_REPAIR_RULES)

    diagnostics: list[str] = []
    if dims and len(dims) == 3:
        sw = sorted(round(float(x), 1) for x in dims)
        inflated = sorted(
            [sw[0], round(sw[1] + rng.choice([60.0, 120.0, 220.0]), 1), round(sw[2] + rng.choice([80.0, 200.0, 400.0]), 1)]
        )
        diagnostics.append(f"world sorted extents {inflated} mm != target {sw} mm (tol 150.0 mm)")

    prim_names = sorted(m3d._primitive_names(clean))
    if len(prim_names) >= 2:
        a_n, b_n = prim_names[0], prim_names[min(1, len(prim_names) - 1)]
        diagnostics.append(
            f"coplanar overlapping faces causing Z-fighting: {a_n} & {b_n} share coplanar outer plane (offset one face by >=4mm or trim cleanly)"
        )
        diagnostics.append(
            f"disconnected floating mesh(es) require flush 0mm surface contact with main structure: {prim_names[-1]}"
        )

    if joints:
        diagnostics.append(f"joints exported [] != required {joints}")
    elif "s3d.cut(" in clean:
        diagnostics.append("ValueError: cut: cutter solid was already consumed; create a fresh solid for each cut")
    else:
        diagnostics.append(
            "ValueError: material: select a supported preset from oak, walnut, pine, birch, steel, brushed_steel, chrome, aluminium, brass, copper, painted_metal, plastic, glossy_plastic, rubber, glass, ceramic, fabric, velvet, leather, marble, concrete, rock, light"
        )

    rng.shuffle(diagnostics)
    out = []
    for diag in diagnostics[:2]:
        user_rep = (
            base_user
            + f"\n\nREQUIRED GEOMETRIC ADJUSTMENTS:\n  * Resolve diagnostic: {sanitize_positive_prose(diag)}\n"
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


def build_stage2(benchmark_ids: set[str]) -> tuple[list[dict], list[dict], list[dict], list[dict], dict, list[dict]]:
    rng = random.Random(SEED)

    # Load queue.json metadata (family, dims_mm, joints, tri_budget)
    queue_by_id: dict[str, dict] = {}
    q_path = ROOT / "sand3d" / "queue.json"
    if q_path.exists():
        for entry in json.loads(q_path.read_text(encoding="utf-8")):
            if isinstance(entry, dict) and entry.get("id"):
                queue_by_id[entry["id"]] = entry

    # 1. Collect ALL AST-inlined single-piece CubicWave programs
    cw_candidates: list[dict] = []
    seen_ids: set[str] = set()
    skipped_too_long = 0
    for prog_path in sorted((ROOT / "sand3d" / "programs").glob("*.py")):
        pid = prog_path.stem
        if pid in benchmark_ids or pid in seen_ids or not isa.is_single_piece_program(prog_path):
            continue
        try:
            inlined = isa.inline_cubicwave_program(prog_path)
        except Exception:
            continue
        if not inlined or "def build(" not in inlined or not is_valid_python(inlined):
            continue
        if len(inlined) > 16000:
            skipped_too_long += 1
            continue
        seen_ids.add(pid)
        q_meta = queue_by_id.get(pid) or {}
        doc = m3d.extract_docstring(inlined) or f"{q_meta.get('family', 'c12')} piece {pid.replace('_', ' ')}"
        cw_candidates.append(
            {
                "id": pid,
                "source": "cubicwave_inlined",
                "family": q_meta.get("family") or pid.split("_")[0],
                "description": sanitize_positive_prose(doc),
                "dims_mm": q_meta.get("dims_mm"),
                "joints": q_meta.get("joints") or [],
                "tri_budget": q_meta.get("tri_budget"),
                "code": strip_main(inlined),
            }
        )

    # 2. Collect ALL compiler- & visually-verified Metropolis out_sand3d_hf programs (strictly excluding benchmark_ids)
    master_q_by_id: dict[str, dict] = {}
    mq_path = ROOT / "docs" / "metropolis-work-orders" / "master_queue.jsonl"
    if mq_path.is_file():
        for ln in mq_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                if row.get("id"):
                    master_q_by_id[row["id"]] = row
    mega_q_path = ROOT / "docs" / "metropolis-work-orders" / "mega_wishlist_queue.jsonl"
    if mega_q_path.is_file():
        for ln in mega_q_path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                row = json.loads(ln)
                if row.get("id"):
                    master_q_by_id.setdefault(row["id"], row)

    # Exclude any human/verifier-flagged visual duds from training even if numerically valid
    VISUAL_DUD_IDS = {
        "loveseat_roll_arm_fabric",
        "kit_bowl_mixing_steel",
    }

    hf_candidates: list[dict] = []
    for rec_p in sorted((ROOT / "out_sand3d_hf" / "receipts").glob("*.json")):
        vid = rec_p.stem
        if vid in benchmark_ids or vid in seen_ids or vid in VISUAL_DUD_IDS or vid.startswith("_"):
            continue
        py_p = ROOT / "out_sand3d_hf" / f"{vid}.py"
        if not py_p.is_file():
            continue
        try:
            rec = json.loads(rec_p.read_text(encoding="utf-8"))
        except Exception:
            continue
        chk = rec.get("check") or rec
        if not chk.get("ok"):
            continue
        code = strip_main(py_p.read_text(encoding="utf-8", errors="replace"))
        if not is_valid_python(code) or "def build(" not in code or len(code) > 16000:
            continue
        seen_ids.add(vid)
        mq = master_q_by_id.get(vid) or {}
        desc = rec.get("prompt") or mq.get("prompt") or m3d.extract_docstring(code) or vid.replace("_", " ")
        tier_src = f"metropolis_{mq.get('tier', 'verified').replace('-', '_')}"
        hf_candidates.append(
            {
                "id": vid,
                "source": tier_src,
                "family": vid.split("_")[0],
                "description": sanitize_positive_prose(desc),
                "dims_mm": chk.get("world_dims_sorted_mm") or mq.get("dims_mm"),
                "joints": chk.get("joints") or mq.get("joints") or [],
                "tri_budget": mq.get("tri_budget"),
                "code": code,
            }
        )

    # 3. Collect ALL verified game-world mashup programs in out_sand3d_mashup/**/*.py
    mashup_candidates: list[dict] = []
    mashup_root = ROOT / "out_sand3d_mashup"
    if mashup_root.is_dir():
        for py_p in sorted(mashup_root.rglob("*.py")):
            vid = py_p.stem
            if vid in benchmark_ids or vid in seen_ids or vid in VISUAL_DUD_IDS or vid.startswith("_"):
                continue
            code = strip_main(py_p.read_text(encoding="utf-8", errors="replace"))
            if not is_valid_python(code) or "def build(" not in code or len(code) > 16000:
                continue
            seen_ids.add(vid)
            mq = master_q_by_id.get(vid) or {}
            desc = mq.get("prompt") or m3d.extract_docstring(code) or vid.replace("_", " ")
            sub_dir = py_p.parent.name
            mashup_candidates.append(
                {
                    "id": vid,
                    "source": f"mashup_{sub_dir}",
                    "family": vid.split("_")[0],
                    "description": sanitize_positive_prose(desc),
                    "dims_mm": mq.get("dims_mm"),
                    "joints": mq.get("joints") or [],
                    "tri_budget": mq.get("tri_budget"),
                    "code": code,
                }
            )

    all_s2 = cw_candidates + hf_candidates + mashup_candidates
    print(
        f"[v6] Verifying {len(all_s2)} Stage-2 programs ({len(cw_candidates)} AST-inlined CubicWave [skipped_long={skipped_too_long}] + {len(hf_candidates)} verified Metropolis out_sand3d_hf + {len(mashup_candidates)} out_sand3d_mashup)...",
        flush=True,
    )
    verdicts = parallel_verify(all_s2, mode="stage2", workers=8, chunk_size=40)

    clean_records: list[dict] = []
    by_source: Counter[str] = Counter()
    fail_reasons: Counter[str] = Counter()
    jointed_unique = 0
    lock_joint_pieces = 0

    for r in all_s2:
        v = verdicts.get(r["id"])
        if not v or not v.get("ok"):
            for pr in (v or {}).get("problems") or ["unknown"]:
                fail_reasons[pr.split(":")[0]] += 1
            continue
        by_source[r["source"]] += 1
        real_joints = v.get("joints") or []
        if real_joints:
            jointed_unique += 1
        if any(j.endswith("_lock") or "_lock_" in j for j in real_joints):
            lock_joint_pieces += 1
        clean_records.append(
            {
                **r,
                "dims_mm": v["dims_mm"],
                "joints": real_joints,
                "part_count": v["part_count"],
                "tri_count": v["tri_count"],
                "fill_ratio": v["fill_ratio"],
            }
        )

    print(
        f"[v6] Clean Stage-2 unique programs: {len(clean_records)} "
        f"(by_source={dict(by_source)}, jointed={jointed_unique}, lock_joint_pieces={lock_joint_pieces}, "
        f"fail_reasons={dict(fail_reasons.most_common(6))})",
        flush=True,
    )

    briefs = m3d.collect_work_order_briefs({r["id"] for r in clean_records})
    pids_sorted = sorted(r["id"] for r in clean_records)
    rng.shuffle(pids_sorted)
    n_val = max(24, int(len(pids_sorted) * 0.08))
    n_test = max(16, int(len(pids_sorted) * 0.05))
    val_ids = set(pids_sorted[:n_val])
    test_ids = set(pids_sorted[n_val : n_val + n_test])

    train_rows: list[dict] = []
    valid_rows: list[dict] = []
    test_rows: list[dict] = []
    grpo_s2: list[dict] = []
    repair_count = 0

    for r in clean_records:
        pid = r["id"]
        is_val = pid in val_ids
        is_test = pid in test_ids
        target = valid_rows if is_val else (test_rows if is_test else train_rows)

        desc_clean = sanitize_positive_prose(r["description"])
        u1 = m3d.format_user_spec(
            pid, desc_clean, dims_mm=r["dims_mm"], joints=r["joints"], tri_budget=r.get("tri_budget")
        )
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

        # Terse brief row (autonomous dimensioning + exact joint compliance)
        terse_desc = sanitize_positive_prose(pid.replace("_", " "))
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

        # Work-order brief rows
        for brief in briefs.get(pid, [])[:2]:
            brief_pos = sanitize_positive_prose(brief)
            u3 = m3d.format_user_spec(
                pid, f"Work order:\n{brief_pos}\n\nBuild the piece `{pid}`.", dims_mm=r["dims_mm"], joints=r["joints"]
            )
            target.append(
                {
                    "messages": [
                        {"role": "system", "content": m3d.LORA_SFT_SYSTEM},
                        {"role": "user", "content": u3},
                        {"role": "assistant", "content": f"```python\n{r['code'].rstrip()}\n```"},
                    ]
                }
            )

        if not is_val and not is_test:
            rep_rows = make_single_turn_repair_rows({**r, "description": desc_clean}, rng)
            train_rows.extend(rep_rows)
            repair_count += len(rep_rows)
            grpo_s2.append(
                {
                    "id": pid,
                    "source": r["source"],
                    "prompt": desc_clean,
                    "dims_mm": r["dims_mm"],
                    "joints": r["joints"],
                    "tri_budget": r.get("tri_budget") or max(1200, int(r["tri_count"] * 1.4)),
                    "ref_part_count": r["part_count"],
                    "ref_tris": r["tri_count"],
                    "ref_fill_ratio": r["fill_ratio"],
                }
            )

    rng.shuffle(train_rows)
    stats = {
        "stage2_candidates_checked": len(all_s2),
        "stage2_skipped_over_16k_chars": skipped_too_long,
        "stage2_clean_unique_programs": len(clean_records),
        "stage2_by_source": dict(by_source),
        "stage2_jointed_unique": jointed_unique,
        "stage2_lock_joint_pieces": lock_joint_pieces,
        "stage2_train_rows": len(train_rows),
        "stage2_valid_rows": len(valid_rows),
        "stage2_test_rows": len(test_rows),
        "stage2_single_turn_repair_rows": repair_count,
        "stage2_fail_reasons": dict(fail_reasons.most_common(10)),
        "stage2_has_c12_elevator_3x3": any(r["id"] == "c12_elevator_3x3" for r in clean_records),
        "stage2_has_c12_hotel_entrance_auto_6x3": any(r["id"] == "c12_hotel_entrance_auto_6x3" for r in clean_records),
    }
    return train_rows, valid_rows, test_rows, grpo_s2, stats, clean_records


def assert_positive_prose_all(rows: list[dict], split_name: str) -> None:
    for idx, row in enumerate(rows):
        for role_idx, role_name in ((0, "system"), (1, "user")):
            txt = row["messages"][role_idx]["content"]
            m = BANNED_NEGATIVE_RE.search(txt)
            if m:
                raise AssertionError(
                    f"Pink elephant {m.group(0)!r} in {split_name}[{idx}] ({role_name}): {txt[:160]!r}"
                )


def build_five_audit_samples(s1_recs: list[dict], s2_recs: list[dict]) -> list[dict]:
    """Select 5 diverse real audit samples (1 articraft, 1 simready/automate, 1 ground-tagged nature,
    1 inlined CubicWave elevator with *_lock joints, 1 CubicWave C12 architectural/door piece)."""
    samples: list[dict] = []

    def _pack(label: str, r: dict) -> dict:
        u = m3d.format_user_spec(r["id"], r["description"], dims_mm=r["dims_mm"], joints=r["joints"])
        lines = r["code"].splitlines()
        return {
            "audit_slot": label,
            "id": r["id"],
            "source": r["source"],
            "dims_mm": r["dims_mm"],
            "joints": r["joints"],
            "part_count": r["part_count"],
            "tri_count": r["tri_count"],
            "fill_ratio": r["fill_ratio"],
            "code_lines": len(lines),
            "code_chars": len(r["code"]),
            "has_s3d_local": "s3d.local(" in r["code"],
            "has_nature_ground_tag": isa.NATURE_GROUND_TAG in r["description"],
            "user_prompt": u,
            "code_head": "\n".join(lines[:35]),
            "code_tail": "\n".join(lines[-20:]) if len(lines) > 35 else "",
        }

    # 1. Articraft jointed mechanism with s3d.local
    art = next((r for r in s1_recs if r["source"] == "sand3d-articraft" and r["joints"] and "s3d.local(" in r["code"]), None)
    if art:
        samples.append(_pack("1_sand3d_articraft_jointed_s3d_local", art))

    # 2. Simready / Automate real prop
    sim = next((r for r in s1_recs if r["source"] in ("sand3d-simready", "sand3d-automate") and r["joints"]), None) or next(
        (r for r in s1_recs if r["source"] == "sand3d-simready"), None
    )
    if sim:
        samples.append(_pack("2_sand3d_simready_or_automate", sim))

    # 3. Ground-tagged stylized low-poly sand3d-nature
    nat = next((r for r in s1_recs if r["source"] == "sand3d-nature" and r.get("has_nature_ground")), None) or next(
        (r for r in s1_recs if r["source"] == "sand3d-nature"), None
    )
    if nat:
        samples.append(_pack("3_sand3d_nature_ground_tagged", nat))

    # 4. Inlined CubicWave c12_elevator_3x3 (15 joints including *_lock!)
    elev = next((r for r in s2_recs if r["id"] == "c12_elevator_3x3"), None) or next(
        (r for r in s2_recs if any(j.endswith("_lock") for j in r["joints"])), None
    )
    if elev:
        samples.append(_pack("4_cubicwave_inlined_elevator_lock_joints", elev))

    # 5. CubicWave C12 architectural/door piece (rambler / fae / hotel)
    arch = next(
        (r for r in s2_recs if r["id"].startswith(("c12_rambler_", "c12_hotel_", "c12_fae_")) and r["joints"] and r["id"] != "c12_elevator_3x3"),
        None,
    ) or next((r for r in s2_recs if r["id"] != "c12_elevator_3x3"), None)
    if arch:
        samples.append(_pack("5_cubicwave_c12_architectural_door", arch))

    return samples


def main() -> int:
    t0 = time.monotonic()
    reuse_s1 = "--reuse-stage1" in sys.argv
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    bench_items = json.loads(BENCHMARK_50_PATH.read_text(encoding="utf-8")) if BENCHMARK_50_PATH.exists() else []
    benchmark_ids = {it["id"] for it in bench_items}
    print(f"[v6] Strictly holding out {len(benchmark_ids)} benchmark IDs from Stage 2. Zero synthetic archetypes!", flush=True)

    if reuse_s1 and (OUT_DIR / "stage1_train.jsonl").is_file() and (OUT_DIR / "stage1_valid.jsonl").is_file() and (OUT_DIR / "receipt.json").is_file():
        print("[v6] Reusing verified Stage-1 files from disk (--reuse-stage1)...", flush=True)
        s1_tr = [json.loads(ln) for ln in (OUT_DIR / "stage1_train.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        s1_va = [json.loads(ln) for ln in (OUT_DIR / "stage1_valid.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        prev_rec = json.loads((OUT_DIR / "receipt.json").read_text(encoding="utf-8"))
        prev_s1_n = int(prev_rec.get("grpo_prompts_stage1", 400))
        prev_grpo = [json.loads(ln) for ln in (OUT_DIR / "grpo_prompts_v6.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
        s1_grpo = prev_grpo[-prev_s1_n:] if prev_s1_n > 0 else []
        s1_stats = {k: v for k, v in prev_rec.items() if k.startswith("stage1_") or k in ("pulled_by_repo", "nature_ground_tagged_candidates")}
        s1_recs = []
    else:
        s1_tr, s1_va, s1_grpo, s1_stats, s1_recs = build_stage1()
    s2_tr, s2_va, s2_te, s2_grpo, s2_stats, s2_recs = build_stage2(benchmark_ids)

    for split_name, rlist in (
        ("stage1_train", s1_tr),
        ("stage1_valid", s1_va),
        ("stage2_train", s2_tr),
        ("stage2_valid", s2_va),
        ("stage2_test", s2_te),
    ):
        assert_positive_prose_all(rlist, split_name)

    grpo_prompts = s2_grpo + s1_grpo
    for idx, gp in enumerate(grpo_prompts):
        m = BANNED_NEGATIVE_RE.search(gp["prompt"])
        if m:
            raise AssertionError(f"Pink elephant {m.group(0)!r} in grpo_prompts[{idx}]: {gp['prompt']!r}")

    files = {
        "stage1_train.jsonl": s1_tr,
        "stage1_valid.jsonl": s1_va,
        "stage2_train.jsonl": s2_tr,
        "stage2_valid.jsonl": s2_va,
        "stage2_test.jsonl": s2_te,
        "grpo_prompts_v6.jsonl": grpo_prompts,
    }
    for fname, rows in files.items():
        (OUT_DIR / fname).write_text("\n".join(json.dumps(x) for x in rows) + "\n", encoding="utf-8")

    audit_samples = build_five_audit_samples(s1_recs, s2_recs)
    (OUT_DIR / "samples_for_audit.json").write_text(json.dumps(audit_samples, indent=2) + "\n", encoding="utf-8")

    receipt = {
        "version": "v6",
        "elapsed_sec": round(time.monotonic() - t0, 1),
        "synthetic_slop_rows": 0,
        "held_out_benchmark_ids": len(benchmark_ids),
        "positive_prose_verified_system_and_user": True,
        "grpo_prompts_total": len(grpo_prompts),
        "grpo_prompts_stage2": len(s2_grpo),
        "grpo_prompts_stage1": len(s1_grpo),
        **s1_stats,
        **s2_stats,
        "out_dir": str(OUT_DIR),
        "uploaded_to_hf": False,
    }
    (OUT_DIR / "receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("[v6] DATASET RECEIPT:\n" + json.dumps(receipt, indent=2), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
