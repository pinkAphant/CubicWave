#!/usr/bin/env python3
"""Kolmogorov Night Factory — resumable, supervised overnight LoRA + RGB555 dither loop.

Runs tools/night_factory_manifest.json across:
  - `--backend local` (default, $0.00 Apple Silicon `draw-things-cli` using paid Krea 2 LoRAs)
  - `--backend fal`   (cloud `fal-ai/krea-2/turbo/lora` using FAL_KEY)

For EVERY queued item, writes:
  1. Raw Kolmogorov LoRA render:      `<out>/<mode>/<category>/<job_id>.png`
  2. Hardware RGB555 Bayer dithered:  `<out>/<mode>/<category>/<job_id>_rgb555.png`
  3. Provenance + timing receipt:     `<out>/receipts/<job_id>.json`
  4. Live supervisor heartbeat:       `<out>/status.json`

When `--loop-forever` is passed and all manifest items finish, automatically increments
`round` + deterministic seed offset and starts another pass until `--max-hours` or disk guard triggers.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools import kolmogorov_generate as kg  # noqa: E402
from tools.rgb555_dither import process_image as dither_image  # noqa: E402

MANIFEST_DEFAULT = ROOT / "tools" / "night_factory_manifest.json"
OUT_DEFAULT = ROOT / "renders" / "night_factory"
WEIGHTS_DIR = ROOT / "Kolmogorov-LoRA" / "weights"
DECK_TO_RECEIPT = {
    "world": WEIGHTS_DIR / "landscape-1000steps-1024.result.json",
    "people": WEIGHTS_DIR / "person-1000steps-1024.result.json",
    "cars": WEIGHTS_DIR / "vehicle-1000steps-1024.result.json",
}


def load_fal_key() -> str | None:
    if os.environ.get("FAL_KEY"):
        return os.environ["FAL_KEY"]
    for candidate in (ROOT / ".env", ROOT.parent.parent / "Holonoobs" / ".env"):
        if candidate.is_file():
            for line in candidate.read_text().splitlines():
                line = line.strip()
                if line.startswith("FAL_KEY="):
                    val = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if val:
                        os.environ["FAL_KEY"] = val
                        return val
    return None


def free_gb(path: Path) -> float:
    usage = shutil.disk_usage(path)
    return round(usage.free / (1024**3), 2)


def generate_one_local(
    config: dict,
    *,
    deck: str,
    prompt: str,
    width: int,
    height: int,
    steps: int,
    cfg: float,
    seed: int,
    lora_weight: float,
    dest: Path,
) -> float:
    fake_preset = {"name": f"night_{deck}", "deck": deck, "prompt": prompt, "seed": seed, "cfg": cfg}
    cmd = kg.build_command(
        config,
        fake_preset,
        dest,
        prompt=prompt,
        width=width,
        height=height,
        seed=seed,
        steps=steps,
        lora_weight=lora_weight,
    )
    dest.parent.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()
    proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    elapsed = round(time.monotonic() - t0, 2)
    if proc.returncode != 0 or not dest.exists():
        tail = (proc.stderr or proc.stdout or "")[-600:]
        raise RuntimeError(f"draw-things-cli failed (rc={proc.returncode}): {tail}")
    return elapsed


def generate_one_fal(
    *,
    deck: str,
    prompt: str,
    width: int,
    height: int,
    steps: int,
    cfg: float,
    seed: int,
    lora_weight: float,
    dest: Path,
) -> float:
    if not load_fal_key():
        raise RuntimeError("FAL_KEY not found in environment or .env")
    import fal_client  # type: ignore

    lora_url = json.loads(DECK_TO_RECEIPT[deck].read_text())["result"]["lora_file"]["url"]
    t0 = time.monotonic()
    result = fal_client.subscribe(
        "fal-ai/krea-2/turbo/lora",
        arguments={
            "prompt": prompt,
            "loras": [{"path": lora_url, "scale": lora_weight}],
            "image_size": {"width": width, "height": height},
            "num_inference_steps": steps,
            "guidance_scale": cfg,
            "seed": seed,
        },
    )
    img_url = result["images"][0]["url"]
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(img_url) as resp:
        dest.write_bytes(resp.read())
    return round(time.monotonic() - t0, 2)


def write_status(out_dir: Path, payload: dict) -> None:
    status_path = out_dir / "status.json"
    tmp = status_path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(payload, indent=2) + "\n")
    tmp.replace(status_path)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--manifest", type=Path, default=MANIFEST_DEFAULT)
    parser.add_argument("--out", type=Path, default=OUT_DEFAULT)
    parser.add_argument("--backend", choices=("local", "fal"), default="local")
    parser.add_argument("--size", type=int, help="Override square resolution (default from manifest: 512).")
    parser.add_argument("--steps", type=int, help="Override inference steps (default: 8).")
    parser.add_argument("--mode", choices=("all", "normal", "extra_dither_grungy"), default="all")
    parser.add_argument("--limit", type=int, default=0, help="Stop after generating N new raw images (0 = no count cap).")
    parser.add_argument("--max-hours", type=float, default=10.0, help="Wall-clock safety cap in hours (0 = unlimited).")
    parser.add_argument("--min-free-gb", type=float, default=8.0, help="Stop cleanly if free disk drops below this GB.")
    parser.add_argument("--loop-forever", action="store_true", help="Keep cycling new seeds over the manifest until max-hours.")
    args = parser.parse_args(argv)

    manifest = json.loads(args.manifest.read_text())
    defaults = manifest["defaults"]
    width = int(args.size or defaults["width"])
    height = int(args.size or defaults["height"])
    steps = int(args.steps or defaults["steps"])
    cfg = float(defaults["cfg"])

    config = kg.load_presets()
    if args.backend == "local":
        kg.link_loras()
        kg.ensure_drawthings_loras()

    args.out.mkdir(parents=True, exist_ok=True)
    receipts_dir = args.out / "receipts"
    receipts_dir.mkdir(parents=True, exist_ok=True)

    start_mono = time.monotonic()
    started_iso = datetime.now(timezone.utc).isoformat()
    deadline = start_mono + args.max_hours * 3600.0 if args.max_hours > 0 else None

    completed_new = 0
    skipped_existing = 0
    errors: list[dict] = []
    timings: list[float] = []
    epoch_round = 0

    base_jobs = [j for j in manifest["jobs"] if args.mode == "all" or j["mode"] == args.mode]
    if not base_jobs:
        parser.error("No jobs matched filter.")

    print(
        f"[night-factory] backend={args.backend} res={width}x{height} steps={steps} "
        f"queued_per_pass={len(base_jobs)} limit={args.limit or 'unlimited'} max_hours={args.max_hours}",
        flush=True,
    )

    while True:
        epoch_round += 1
        seed_offset = (epoch_round - 1) * 100000
        round_suffix = "" if epoch_round == 1 else f"_r{epoch_round}"

        for idx, job in enumerate(base_jobs, 1):
            if args.limit and completed_new >= args.limit:
                print(f"[done] Reached --limit {args.limit} new images.", flush=True)
                write_status(args.out, {
                    "state": "completed_limit",
                    "backend": args.backend,
                    "resolution": f"{width}x{height}",
                    "started_at": started_iso,
                    "updated_at": datetime.now(timezone.utc).isoformat(),
                    "completed_new": completed_new,
                    "skipped_existing": skipped_existing,
                    "avg_sec_per_image": round(sum(timings) / len(timings), 2) if timings else None,
                    "timings_sec": timings[-20:],
                    "free_disk_gb": free_gb(args.out),
                    "errors": errors[-10:],
                })
                return 0

            if deadline and time.monotonic() >= deadline:
                print(f"[done] Reached --max-hours {args.max_hours} cutoff.", flush=True)
                write_status(args.out, {
                    "state": "completed_time_cap",
                    "backend": args.backend,
                    "resolution": f"{width}x{height}",
                    "started_at": started_iso,
                    "updated_at": datetime.now(timezone.utc).isoformat(),
                    "completed_new": completed_new,
                    "skipped_existing": skipped_existing,
                    "avg_sec_per_image": round(sum(timings) / len(timings), 2) if timings else None,
                    "free_disk_gb": free_gb(args.out),
                    "errors": errors[-10:],
                })
                return 0

            avail = free_gb(args.out)
            if avail < args.min_free_gb:
                print(f"[disk-guard] Free disk {avail} GB < {args.min_free_gb} GB; stopping cleanly.", flush=True)
                write_status(args.out, {
                    "state": "stopped_disk_guard",
                    "free_disk_gb": avail,
                    "completed_new": completed_new,
                })
                return 0

            job_id = f"{job['job_id']}{round_suffix}"
            seed = int(job["seed"]) + seed_offset
            raw_dest = args.out / job["mode"] / job["category"] / f"{job_id}.png"
            dither_dest = args.out / f"{job['mode']}_rgb555" / job["category"] / f"{job_id}_rgb555.png"
            rec_dest = receipts_dir / f"{job_id}.json"

            if raw_dest.exists() and raw_dest.stat().st_size > 0 and dither_dest.exists():
                skipped_existing += 1
                continue

            write_status(args.out, {
                "state": "running",
                "backend": args.backend,
                "resolution": f"{width}x{height}",
                "round": epoch_round,
                "current_index_in_pass": idx,
                "pass_total": len(base_jobs),
                "current_job_id": job_id,
                "current_category": job["category"],
                "current_mode": job["mode"],
                "started_at": started_iso,
                "updated_at": datetime.now(timezone.utc).isoformat(),
                "completed_new": completed_new,
                "skipped_existing": skipped_existing,
                "avg_sec_per_image": round(sum(timings) / len(timings), 2) if timings else None,
                "free_disk_gb": avail,
                "errors_count": len(errors),
            })

            print(
                f"[{completed_new + 1}] ({job['mode']}/{job['category']}) {job_id} "
                f"[deck={job['deck']} w={job['lora_weight']} {width}x{height} s={seed}]...",
                flush=True,
            )

            try:
                if args.backend == "local":
                    elapsed = generate_one_local(
                        config,
                        deck=job["deck"],
                        prompt=job["prompt"],
                        width=width,
                        height=height,
                        steps=steps,
                        cfg=cfg,
                        seed=seed,
                        lora_weight=float(job["lora_weight"]),
                        dest=raw_dest,
                    )
                else:
                    elapsed = generate_one_fal(
                        deck=job["deck"],
                        prompt=job["prompt"],
                        width=width,
                        height=height,
                        steps=steps,
                        cfg=cfg,
                        seed=seed,
                        lora_weight=float(job["lora_weight"]),
                        dest=raw_dest,
                    )

                dcfg = job["dither"]
                dither_t0 = time.monotonic()
                dither_image(
                    raw_dest,
                    dither_dest,
                    pixel_step=int(dcfg["pixel_step"]),
                    dither_strength=float(dcfg["strength"]),
                    grunge_contrast=float(dcfg["contrast"]),
                    shadow_crush=float(dcfg["crush"]),
                    bits_per_channel=int(dcfg["bits"]),
                )
                dither_sec = round(time.monotonic() - dither_t0, 3)

                timings.append(elapsed)
                completed_new += 1
                rec = {
                    "job_id": job_id,
                    "round": epoch_round,
                    "cycle": job["cycle"],
                    "mode": job["mode"],
                    "category": job["category"],
                    "archetype_id": job["archetype_id"],
                    "deck": job["deck"],
                    "backend": args.backend,
                    "width": width,
                    "height": height,
                    "steps": steps,
                    "cfg": cfg,
                    "lora_weight": job["lora_weight"],
                    "seed": seed,
                    "prompt": job["prompt"],
                    "raw_png": str(raw_dest.relative_to(ROOT)),
                    "rgb555_png": str(dither_dest.relative_to(ROOT)),
                    "raw_sha256": hashlib.sha256(raw_dest.read_bytes()).hexdigest(),
                    "rgb555_sha256": hashlib.sha256(dither_dest.read_bytes()).hexdigest(),
                    "gen_sec": elapsed,
                    "dither_sec": dither_sec,
                    "created_at": datetime.now(timezone.utc).isoformat(),
                }
                rec_dest.write_text(json.dumps(rec, indent=2) + "\n")
                avg = round(sum(timings) / len(timings), 1)
                print(
                    f"  -> OK in {elapsed}s (+{dither_sec}s RGB555 dither, rolling avg {avg}s/img): "
                    f"{raw_dest.relative_to(ROOT)}",
                    flush=True,
                )
            except Exception as exc:  # noqa: BLE001
                err_rec = {
                    "job_id": job_id,
                    "error": str(exc),
                    "at": datetime.now(timezone.utc).isoformat(),
                }
                errors.append(err_rec)
                print(f"  -> ERROR on {job_id}: {exc}", file=sys.stderr, flush=True)
                time.sleep(2.0)

        if not args.loop_forever:
            break

    write_status(args.out, {
        "state": "completed_manifest",
        "backend": args.backend,
        "resolution": f"{width}x{height}",
        "started_at": started_iso,
        "updated_at": datetime.now(timezone.utc).isoformat(),
        "completed_new": completed_new,
        "skipped_existing": skipped_existing,
        "avg_sec_per_image": round(sum(timings) / len(timings), 2) if timings else None,
        "free_disk_gb": free_gb(args.out),
        "errors": errors[-10:],
    })
    print(f"[done] Finished {completed_new} new images ( + {completed_new} RGB555 dither twins ).", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
