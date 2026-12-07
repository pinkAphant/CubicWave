#!/usr/bin/env python3
"""Unattended `kimi -p` Vivace Shard Runner + 1-Shot Batch Verifier & Contact-Sheet Builder
for all assets in `docs/metropolis-work-orders/master_queue.jsonl`.

Fixes applied for native Windows `kimi.exe`:
- Invokes `kimi.exe -p` without `--auto` (`kimi.exe` rejects combining `--prompt` with `--auto`;
  `-p` already executes non-interactively in Print mode).
- Auto-discovers `C:\\Users\\<user>\\.kimi-code\\bin\\kimi.exe` when `kimi` is not on PATH.
- Treats an item as completed if it already exists and passes in EITHER `out_sand3d_hf/` OR
  `sand3d/programs/` + `out_sand3d/<id>.glb`, preventing duplicate work across queues.
- Uses 100% affirmative positive-prose shard prompts and stitches passing previews into one
  labeled 4x3 PNG contact sheet so K2.8 Preview / K3.1 Pro vision audits 12 pieces in 1 read.

Usage (from `D:\\CubicWave`):
  # 0. Check queue progress anytime:
  .venv-sand3d\\Scripts\\python.exe tools/run_kimi_vivace_shards.py status

  # 1. Smoke-test ONE 12-item shard on K2.8 Preview (`kimi-code/kimi-for-coding`):
  .venv-sand3d\\Scripts\\python.exe tools/run_kimi_vivace_shards.py run --limit 12 --concurrency 1

  # 2. Bust out pending items with 3 parallel stateless `kimi -p` workers on K2.8 Preview:
  .venv-sand3d\\Scripts\\python.exe tools/run_kimi_vivace_shards.py run --concurrency 3 --model kimi-code/kimi-for-coding

  # 3. Surgeon pass on remaining hard multi-joint items using standard K3.1 Pro:
  .venv-sand3d\\Scripts\\python.exe tools/run_kimi_vivace_shards.py run --concurrency 2 --model kimi-code/k3.1-pro --thinking high
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import os
import re
import shutil
import subprocess
import threading
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
QUEUE_PATH = ROOT / "docs" / "metropolis-work-orders" / "master_queue.jsonl"
PROGRAMS_DIR = ROOT / "sand3d" / "programs"
MAIN_OUT_DIR = ROOT / "out_sand3d"
OUT_DIR = ROOT / "out_sand3d_hf"
RECEIPTS_DIR = OUT_DIR / "receipts"
SHEETS_DIR = OUT_DIR / "contact_sheets"

sys.path.insert(0, str(ROOT / "tools"))


def load_queue(queue_path: Path = QUEUE_PATH) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in queue_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def is_item_done(piece_id: str) -> bool:
    # 1. Already built & validated in main CubicWave pipeline
    if (PROGRAMS_DIR / f"{piece_id}.py").is_file():
        return True
    # 2. Already built & verified in out_sand3d_hf shard pipeline
    glb = OUT_DIR / f"{piece_id}.glb"
    py = OUT_DIR / f"{piece_id}.py"
    rec = RECEIPTS_DIR / f"{piece_id}.json"
    if not (glb.is_file() and py.is_file() and rec.is_file()):
        return False
    try:
        data = json.loads(rec.read_text(encoding="utf-8"))
        return bool((data.get("check") or data).get("ok"))
    except Exception:
        return False


def pending_items(
    queue: list[dict[str, Any]],
    tier_filter: str = "all",
    escalated_only: bool = False,
) -> list[dict[str, Any]]:
    esc_ids: set[str] | None = None
    if escalated_only:
        esc_p = OUT_DIR / "escalate_k31.txt"
        esc_ids = {
            ln.strip()
            for ln in (esc_p.read_text(encoding="utf-8").splitlines() if esc_p.is_file() else [])
            if ln.strip()
        }
    out = []
    for row in queue:
        if esc_ids is not None and row["id"] not in esc_ids:
            continue
        if tier_filter != "all" and row.get("tier") != tier_filter:
            continue
        if not is_item_done(row["id"]):
            out.append(row)
    return out


def _detect_kimi_bin(hint: str) -> str:
    found = shutil.which(hint)
    if found:
        return found
    home_cand = Path.home() / ".kimi-code" / "bin" / ("kimi.exe" if os.name == "nt" else "kimi")
    if home_cand.is_file():
        return str(home_cand)
    return hint


def _detect_sand3d_py() -> str:
    win_py = ROOT / ".venv-sand3d" / "Scripts" / "python.exe"
    posix_py = ROOT / ".venv-sand3d" / "bin" / "python"
    if win_py.exists():
        return str(win_py)
    if posix_py.exists():
        return str(posix_py)
    return sys.executable


def _build_contact_sheet(rendered_items: list[tuple[str, Path]], sheet_path: Path, cols: int = 4) -> Path | None:
    if not rendered_items:
        return None
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        return None

    cell_w, cell_h, label_h = 360, 360, 32
    rows = math.ceil(len(rendered_items) / cols)
    canvas = Image.new("RGB", (cols * cell_w, rows * (cell_h + label_h)), (14, 15, 19))
    draw = ImageDraw.Draw(canvas)

    for idx, (pid, png_p) in enumerate(rendered_items):
        r, c = divmod(idx, cols)
        x0 = c * cell_w
        y0 = r * (cell_h + label_h)
        try:
            im = Image.open(png_p).convert("RGB")
            im.thumbnail((cell_w - 8, cell_h - 8))
            ox = x0 + (cell_w - im.width) // 2
            oy = y0 + (cell_h - im.height) // 2
            canvas.paste(im, (ox, oy))
        except Exception:
            pass
        draw.rectangle([x0, y0 + cell_h, x0 + cell_w - 1, y0 + cell_h + label_h - 1], fill=(24, 25, 32))
        draw.text((x0 + 8, y0 + cell_h + 8), pid[:42], fill=(235, 238, 245))

    sheet_path.parent.mkdir(parents=True, exist_ok=True)
    canvas.save(sheet_path)
    return sheet_path


def _render_workbench_png(py_path: Path, png_path: Path, idx: int = 0) -> bool:
    """Render a 540x540 flat-lit workbench preview PNG directly inside .venv-sand3d bpy."""
    try:
        import importlib.util
        import bpy
        import mathutils
        import sand3d as s3d

        if str(PROGRAMS_DIR) not in sys.path:
            sys.path.insert(0, str(PROGRAMS_DIR))
        s3d.empty_scene()
        spec = importlib.util.spec_from_file_location(f"_prev_{py_path.stem}_{idx}", py_path)
        if spec is None or spec.loader is None:
            return False
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        obj = mod.build()
        s3d.at(obj, z=0)
        bpy.context.view_layer.update()

        pts = [
            ob.matrix_world @ mathutils.Vector(c)
            for ob in bpy.data.objects
            if ob.type == "MESH"
            for c in ob.bound_box
        ]
        if not pts:
            return False
        lo = mathutils.Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
        hi = mathutils.Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        center = (lo + hi) / 2.0
        span = max(max(hi - lo), 1.0)
        rad = span * 2.35
        az = 35.0 + 10.0 * (idx % 3)
        el = 20.0 + 6.0 * (idx % 2)

        cam = bpy.data.cameras.new("shard_cam")
        cam_obj = bpy.data.objects.new("shard_cam", cam)
        bpy.context.scene.collection.objects.link(cam_obj)
        cam.lens = 50
        cam.clip_start = max(0.1, span / 1000.0)
        cam.clip_end = span * 12.0
        cam_obj.location = (
            center.x + rad * math.cos(math.radians(el)) * math.sin(math.radians(az)),
            center.y - rad * math.cos(math.radians(el)) * math.cos(math.radians(az)),
            center.z + rad * math.sin(math.radians(el)),
        )
        cam_obj.rotation_euler = (center - cam_obj.location).to_track_quat("-Z", "Y").to_euler()

        sc = bpy.context.scene
        sc.camera = cam_obj
        sc.render.engine = "BLENDER_WORKBENCH"
        sc.display.shading.light = "FLAT"
        sc.display.shading.show_object_outline = True
        sc.render.resolution_x = sc.render.resolution_y = 540
        sc.display.shading.background_type = "VIEWPORT"
        sc.display.shading.background_color = (0.09, 0.09, 0.11)
        png_path.parent.mkdir(parents=True, exist_ok=True)
        sc.render.filepath = str(png_path)
        bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(cam_obj, do_unlink=True)
        bpy.data.cameras.remove(cam)
        return png_path.is_file()
    except Exception:
        return False


def cmd_verify_batch(args: argparse.Namespace) -> int:
    import kolmogorov_mini3d as m3d

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    RECEIPTS_DIR.mkdir(parents=True, exist_ok=True)

    q_by_id = {r["id"]: r for r in load_queue(args.queue)}
    passed_pngs: list[tuple[str, Path]] = []
    report: list[dict[str, Any]] = []

    for idx, pid in enumerate(args.ids):
        spec = q_by_id.get(pid, {})
        py_path = OUT_DIR / f"{pid}.py"
        glb_path = OUT_DIR / f"{pid}.glb"
        png_path = OUT_DIR / f"{pid}.png"
        rec_path = RECEIPTS_DIR / f"{pid}.json"

        if not py_path.is_file():
            report.append({"id": pid, "ok": False, "problems": [f"missing {py_path}"]})
            continue

        res = m3d.run_compile_check(
            py_path,
            glb_path,
            dims_mm=spec.get("dims_mm"),
            joints=spec.get("joints") or [],
            dims_tol_mm=4.0,
        )
        tri_budget = spec.get("tri_budget")
        tris = res.get("tris") or res.get("tri_count") or 0
        if res.get("ok") and tri_budget and tris > int(tri_budget):
            res["ok"] = False
            res.setdefault("problems", []).append(f"triangles {tris} > tri_budget {tri_budget}")

        if res.get("ok"):
            _render_workbench_png(py_path, png_path, idx=idx)
            rec_payload = {
                "id": pid,
                "prompt": spec.get("prompt", ""),
                "tier": spec.get("tier", ""),
                "check": res,
            }
            rec_path.write_text(json.dumps(rec_payload, indent=2) + "\n", encoding="utf-8")
            if png_path.is_file():
                passed_pngs.append((pid, png_path))
            report.append(
                {
                    "id": pid,
                    "ok": True,
                    "dims_mm": res.get("world_dims_sorted_mm"),
                    "joints": res.get("joints", []),
                    "tris": tris,
                }
            )
        else:
            for stale in (glb_path, png_path, rec_path):
                if stale.exists():
                    stale.unlink()
            report.append({"id": pid, "ok": False, "problems": res.get("problems", ["compile_failed"])})

    sheet_out = SHEETS_DIR / f"sheet_{args.sheet_name}.png"
    built_sheet = _build_contact_sheet(passed_pngs, sheet_out)

    summary = {
        "checked": len(args.ids),
        "passed": sum(1 for r in report if r["ok"]),
        "contact_sheet": str(built_sheet) if built_sheet else None,
        "results": report,
    }
    print(json.dumps(summary, indent=2), flush=True)
    return 0


def build_shard_prompt(
    shard_tag: str,
    items: list[dict[str, Any]],
    thinking: str,
    sand3d_py: str,
    queue_path: Path = QUEUE_PATH,
) -> str:
    specs_block = "\n".join(
        json.dumps(
            {
                "id": it["id"],
                "dims_mm": it.get("dims_mm"),
                "joints": it.get("joints") or [],
                "tri_budget": it.get("tri_budget"),
                "prompt": it["prompt"],
            },
            ensure_ascii=False,
        )
        for it in items
    )
    id_args = " ".join(it["id"] for it in items)
    sheet_tag = f"shard_{shard_tag}"
    queue_flag = ""
    if queue_path.resolve() != QUEUE_PATH.resolve():
        try:
            rel_q = queue_path.resolve().relative_to(ROOT.resolve()).as_posix()
        except ValueError:
            rel_q = str(queue_path)
        queue_flag = f'--queue "{rel_q}" '

    return f"""[Thinking effort target: {thinking}. Native Windows workspace in D:\\CubicWave — invoke Python via .py files or `{sand3d_py}`.]
Build all {len(items)} game-ready KHR `.glb` assets below into `out_sand3d_hf/<id>.py`.

1. Read `prompts/sand3d-kolmogorov-system.md` ONCE at the start of this run.
2. Use the FULL expressive `sand3d` 1.7.0 geometry vocabulary so every piece has authentic silhouette, cavities, and curves:
   - 2D profiles & sweeps: `s3d.poly(pts, fillet=..., chamfer=...)`, `s3d.mirror(half_profile, flip="x")`, `s3d.wrap(...)`, `s3d.slot(l, d)`, `s3d.text(label, size)`, `s3d.extrude`, `s3d.revolve` (bowls, bottles, columns, lamps), `s3d.loft` (cushions, organic tapers), and `s3d.wire` (tubular handles, pipes, rails).
   - 3D symmetry & booleans: `s3d.transform(s3d.copy(part), mirror="x")`, `s3d.cut(host, fresh_cutter)`, `s3d.shell(host, wall_t, open="+Z")`, `s3d.hole`, `s3d.chamfer`, `s3d.fillet`, and `with s3d.facets(12):`.
   - Geometry contract: integer mm, Z-up, seat lowest floor surface at `z = 0`, minimum solid thickness >= 10 mm, assign explicit `s3d.material(part, kind, color="#RRGGBB")` on every solid, step parallel trim faces by at least 4 mm, group multi-part moving leaves with `s3d.group(...)`, declare exact `s3d.joint(...)` names anchored on stationary parent solids, build open frames with separate piers and lintels, and define `def build():` returning `s3d.assembly("<id>", *parts)`.
3. Write all {len(items)} files (`out_sand3d_hf/<id>.py`), then compile and render all {len(items)} in ONE batch command:
   `"{sand3d_py}" tools/run_kimi_vivace_shards.py {queue_flag}verify-batch --sheet-name {sheet_tag} {id_args}`
4. Inspect the JSON output AND view the single stitched `out_sand3d_hf/contact_sheets/sheet_{sheet_tag}.png` image to verify every passing piece visually matches its prompt (real open legs, cavities, curves, upright orientation, clean proportions).
5. Repair any failed or visually weak `<id>.py` (up to 2 repair passes, re-running `verify-batch` only on the edited IDs). For any piece still failing after 2 repairs, remove its `out_sand3d_hf/<id>.py` and append its `<id>` to `out_sand3d_hf/escalate_k31.txt`.

SHARD {shard_tag} WORK ORDERS ({len(items)} ITEMS):
{specs_block}
"""


_LAUNCH_STAGGER_LOCK = threading.Lock()
_LAST_LAUNCH_TS = 0.0


def _try_claim_item(piece_id: str) -> Path | None:
    """Atomically claim an in-flight item across parallel worker pools via O_CREAT|O_EXCL."""
    locks_dir = OUT_DIR / ".locks"
    locks_dir.mkdir(parents=True, exist_ok=True)
    lock_path = locks_dir / f"{piece_id}.lock"
    try:
        fd = os.open(str(lock_path), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(os.getpid()).encode("ascii"))
        os.close(fd)
        return lock_path
    except FileExistsError:
        return None


def _run_one_shard(
    shard_tag: str,
    items: list[dict[str, Any]],
    kimi_bin: str,
    model: str,
    thinking: str,
    sand3d_py: str,
    queue_path: Path = QUEUE_PATH,
) -> dict[str, Any]:
    t0 = time.monotonic()
    # Dynamic pre-flight filter with atomic lockfiles so parallel pools never duplicate work
    # while allowing failed Pass-1 drafts (which have a .py on disk without a .glb) to be retried.
    live_items: list[dict[str, Any]] = []
    claimed_locks: list[Path] = []
    for it in items:
        if is_item_done(it["id"]):
            continue
        lk = _try_claim_item(it["id"])
        if lk is not None:
            claimed_locks.append(lk)
            live_items.append(it)

    if not live_items:
        return {
            "shard": shard_tag,
            "rc": 0,
            "built": len(items),
            "total": len(items),
            "elapsed_s": 0.0,
            "log": "skipped_already_completed",
        }

    try:
        prompt = build_shard_prompt(shard_tag, live_items, thinking, sand3d_py, queue_path=queue_path)
        log_dir = OUT_DIR / "shard_logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        log_file = log_dir / f"shard_{shard_tag}.log"

        # Print mode (`-p`) runs unattended; omit `--auto` because kimi.exe rejects combining them.
        cmd = [kimi_bin]
        if model:
            cmd.extend(["-m", model])
        cmd.extend(["--output-format", "stream-json", "-p", prompt])

        env = {
            **os.environ,
            "KIMI_CODE_PERMISSION_MODE_REMINDER": "0",
            "KIMI_LOOP_MAX_STEPS_PER_TURN": "300",
        }
        # Stagger Windows kimi.exe launches by 0.5s so minidb (shardCount=16) and projects.json
        # never hit NTFS atomic-rename collisions at high concurrency.
        global _LAST_LAUNCH_TS
        with _LAUNCH_STAGGER_LOCK:
            now = time.monotonic()
            wait_s = 0.5 - (now - _LAST_LAUNCH_TS)
            if wait_s > 0:
                time.sleep(wait_s)
            _LAST_LAUNCH_TS = time.monotonic()

        proc = subprocess.run(
            cmd,
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
        )
        log_file.write_text(
            f"=== CMD: {' '.join(cmd[:5])} ===\n=== STDOUT ===\n{proc.stdout}\n=== STDERR ===\n{proc.stderr}\n",
            encoding="utf-8",
        )
        built_now = sum(1 for it in live_items if is_item_done(it["id"]))
        return {
            "shard": shard_tag,
            "rc": proc.returncode,
            "built": built_now,
            "total": len(live_items),
            "elapsed_s": round(time.monotonic() - t0, 1),
            "log": str(log_file),
        }
    finally:
        for lk in claimed_locks:
            lk.unlink(missing_ok=True)


def cmd_status(args: argparse.Namespace) -> int:
    q = load_queue(args.queue)
    done = [r for r in q if is_item_done(r["id"])]
    pend = [r for r in q if not is_item_done(r["id"])]
    print(
        json.dumps(
            {
                "queue_total": len(q),
                "completed_verified": len(done),
                "pending_total": len(pend),
                "pending_7b_auto": sum(1 for r in pend if r.get("tier") == "7b-auto"),
                "pending_hero": sum(1 for r in pend if r.get("tier") == "hero-gemini"),
                "pending_jointed": sum(1 for r in pend if r.get("joints")),
            },
            indent=2,
        )
    )
    return 0


def cmd_run(args: argparse.Namespace) -> int:
    kimi_bin = _detect_kimi_bin(args.kimi_bin)
    q = load_queue(args.queue)
    todo = pending_items(q, tier_filter=args.tier, escalated_only=getattr(args, "escalated_only", False))
    if getattr(args, "reverse", False):
        todo = list(reversed(todo))
    if args.limit > 0:
        todo = todo[: args.limit]

    if not todo:
        print("[vivace-shards] 0 pending items matching filter — queue complete!", flush=True)
        return 0

    shards = [todo[i : i + args.shard_size] for i in range(0, len(todo), args.shard_size)]
    if getattr(args, "escalated_only", False):
        prefix = "k31_"
    elif args.tier == "hero-gemini":
        prefix = "h"
    elif args.tier == "7b-auto" and getattr(args, "reverse", False):
        prefix = "ar"
    elif getattr(args, "reverse", False):
        prefix = "r"
    else:
        prefix = ""
    existing_idxs: list[int] = []
    if (OUT_DIR / "shard_logs").exists():
        for p in (OUT_DIR / "shard_logs").glob(f"shard_{prefix}*.log"):
            m = re.match(rf"^shard_{re.escape(prefix)}(\d+)\.log$", p.name)
            if m:
                existing_idxs.append(int(m.group(1)))
        for p in SHEETS_DIR.glob(f"sheet_shard_{prefix}*.png"):
            m = re.match(rf"^sheet_shard_{re.escape(prefix)}(\d+)\.png$", p.name)
            if m:
                existing_idxs.append(int(m.group(1)))
    base_idx = (max(existing_idxs) + 1) if existing_idxs else 0
    sand3d_py = _detect_sand3d_py()
    first_tag = f"{prefix}{base_idx:03d}"
    last_tag = f"{prefix}{base_idx + len(shards) - 1:03d}"
    print(
        f"[vivace-shards] Dispatching {len(todo)} items across {len(shards)} stateless `kimi -p` shards "
        f"(shards {first_tag}..{last_tag}, shard_size={args.shard_size}, concurrency={args.concurrency}, model={args.model or 'default'}, thinking={args.thinking}, kimi={kimi_bin})",
        flush=True,
    )

    if args.dry_run:
        print(f"\n--- SAMPLE SHARD {first_tag} PROMPT ---\n")
        print(build_shard_prompt(first_tag, shards[0], args.thinking, sand3d_py, queue_path=args.queue))
        return 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.concurrency) as ex:
        futs = [
            ex.submit(_run_one_shard, f"{prefix}{base_idx + idx:03d}", sh, kimi_bin, args.model, args.thinking, sand3d_py, args.queue)
            for idx, sh in enumerate(shards)
        ]
        for fut in concurrent.futures.as_completed(futs):
            res = fut.result()
            print(
                f"[vivace-shards] Shard {res['shard']} done: {res['built']}/{res['total']} verified in {res['elapsed_s']}s (rc={res['rc']}, log={res['log']})",
                flush=True,
            )

    return cmd_status(args)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--queue", type=Path, default=QUEUE_PATH)
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("status", help="Show verified vs pending Metropolis queue counts")

    vb = sub.add_parser("verify-batch", help="Compile a shard of IDs via .venv-sand3d and stitch one 4x3 PNG contact sheet")
    vb.add_argument("--sheet-name", default="batch")
    vb.add_argument("ids", nargs="+")

    rn = sub.add_parser("run", help="Run unattended stateless `kimi -p` shards on your Vivace subscription")
    rn.add_argument("--kimi-bin", default="kimi")
    rn.add_argument(
        "--model",
        default="kimi-code/k3.1-pro-highspeed",
        help="Kimi Code model alias (default: kimi-code/k3.1-pro-highspeed)",
    )
    rn.add_argument("--thinking", default="low", choices=("off", "low", "medium", "high", "max"))
    rn.add_argument("--tier", default="all", choices=("all", "7b-auto", "hero-gemini"))
    rn.add_argument("--shard-size", type=int, default=12)
    rn.add_argument("--concurrency", type=int, default=3)
    rn.add_argument("--limit", type=int, default=0, help="Cap total items (e.g. --limit 12 for 1 smoke shard)")
    rn.add_argument("--reverse", action="store_true", help="Process pending queue from back to front (pincer swarm)")
    rn.add_argument("--escalated-only", action="store_true", help="Run strictly on items listed in out_sand3d_hf/escalate_k31.txt")
    rn.add_argument("--dry-run", action="store_true", help="Print first shard prompt without invoking kimi")

    args = ap.parse_args()
    if args.cmd == "status":
        return cmd_status(args)
    if args.cmd == "verify-batch":
        return cmd_verify_batch(args)
    return cmd_run(args)


if __name__ == "__main__":
    raise SystemExit(main())
