#!/usr/bin/env python3
"""Human-controlled Kolmogorov Krea 2 LoRA batch factory (55-min GPU VM or fal.ai).

Two real execution backends that ACTUALLY apply your paid Krea 2 LoRAs:
1. `--backend cuda` (for a rented 1-hour GCP/RunPod L4/A100 VM, or Windows RTX 4070 Super):
   - Loads `krea/Krea-2-Turbo` in BF16 via `diffusers.Krea2Pipeline`.
   - Automatically flips your `fal-ai/krea-2-trainer` `.safetensors` keys from
     `base_model.model.blocks.*` -> `transformer.blocks.*` and loads all 3 adapters
     into GPU memory once so switching between cars/people/world takes 0 ms.
   - Enforces a hard `--max-minutes 55` wall-clock cutoff so you never spill into Hour 2,
     writes `blitz_bundle.zip` with all PNGs + SHA-256 receipts, and optionally runs
     `sudo shutdown -h now` when `--shutdown-on-finish` is passed.
2. `--backend fal` (instant cloud proof from your Mac using `FAL_KEY`, zero VM needed):
   - Calls `fal-ai/krea-2/turbo/lora` directly with the hosted `lora_file.url` from
     `Kolmogorov-LoRA/weights/*.result.json`.

Examples:
  # Preview exact job count and runtime estimate without spending a cent:
  python3 tools/kolmogorov_blitz.py --dry-run

  # Generate 1 car right now from Mac via fal.ai (~5 seconds):
  FAL_KEY=... Kolmogorov-LoRA/.venv/bin/python tools/kolmogorov_blitz.py --backend fal --only car_taxi_checker --seeds-per-item 1

  # Full 55-minute GPU VM blitz + zip + auto-shutdown so Hour 2 never bills:
  python3 tools/kolmogorov_blitz.py --backend cuda --max-minutes 55 --seeds-per-item 4 --zip --shutdown-on-finish

  # Windows 11 RTX 4070 Super (12 GB VRAM) local $0 overnight batch:
  python tools/kolmogorov_blitz.py --backend cuda --cpu-offload --max-minutes 0
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.flip_krea2_lora import flip_safetensors  # noqa: E402

MANIFEST_DEFAULT = ROOT / "tools" / "blitz_manifest.json"
OUT_DEFAULT = ROOT / "renders" / "kolmogorov_blitz"
WEIGHTS_DIR = ROOT / "Kolmogorov-LoRA" / "weights"
LORAS_DIR = ROOT / "Kolmogorov-LoRA" / "local" / "loras"

DECK_TO_RECEIPT = {
    "world": WEIGHTS_DIR / "landscape-1000steps-1024.result.json",
    "people": WEIGHTS_DIR / "person-1000steps-1024.result.json",
    "cars": WEIGHTS_DIR / "vehicle-1000steps-1024.result.json",
}
DECK_TO_LOCAL = {
    "world": LORAS_DIR / "kolmogorov_architecture.safetensors",
    "people": LORAS_DIR / "kolmogorov_people.safetensors",
    "cars": LORAS_DIR / "kolmogorov_vehicles.safetensors",
}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def load_lora_url(deck: str) -> str:
    receipt = json.loads(DECK_TO_RECEIPT[deck].read_text())
    return receipt["result"]["lora_file"]["url"]


def ensure_local_lora(deck: str) -> Path:
    dest = DECK_TO_LOCAL[deck]
    receipt = json.loads(DECK_TO_RECEIPT[deck].read_text())
    artifact = receipt["result"]["lora_file"]
    if dest.exists() and dest.stat().st_size == artifact["file_size"]:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    part = dest.with_suffix(".part")
    print(f"[download] {deck} LoRA -> {dest}", flush=True)
    urllib.request.urlretrieve(artifact["url"], part)
    if part.stat().st_size != artifact["file_size"]:
        raise RuntimeError(f"Size mismatch downloading {dest}: {part.stat().st_size}")
    part.replace(dest)
    return dest


def expand_jobs(
    manifest: dict,
    *,
    deck_filter: str = "all",
    only_ids: set[str] | None = None,
    seeds_override: int | None = None,
    scale_override: float | None = None,
    size_override: int | None = None,
) -> list[dict]:
    defaults = manifest["defaults"]
    tail = defaults.get("style_tail", "").strip()
    base_seed = int(defaults.get("base_seed", 42000))
    planned: list[dict] = []

    for idx, item in enumerate(manifest["jobs"]):
        if deck_filter != "all" and item["deck"] != deck_filter:
            continue
        if only_ids and item["id"] not in only_ids:
            continue
        count = int(seeds_override if seeds_override is not None else item.get("seeds_per_item", defaults["seeds_per_item"]))
        width = int(size_override if size_override is not None else item.get("width", defaults["width"]))
        height = int(size_override if size_override is not None else item.get("height", defaults["height"]))
        scale = float(scale_override if scale_override is not None else item.get("lora_scale", defaults["lora_scale"]))
        steps = int(item.get("steps", defaults["steps"]))
        cfg = float(item.get("cfg", defaults["cfg"]))
        raw_prompt = item["prompt"].strip()
        full_prompt = f"{raw_prompt} {tail}".strip() if tail and tail not in raw_prompt else raw_prompt

        for s in range(count):
            seed = int(item.get("seed", base_seed + idx * 100 + s))
            planned.append({
                "id": item["id"],
                "variant": s,
                "filename": f"{item['deck']}/{item['id']}_s{seed}.png",
                "deck": item["deck"],
                "prompt": full_prompt,
                "width": width,
                "height": height,
                "steps": steps,
                "cfg": cfg,
                "lora_scale": scale,
                "seed": seed,
            })
    return planned


def run_fal_batch(jobs: list[dict], out_dir: Path, max_minutes: float) -> list[dict]:
    if not os.environ.get("FAL_KEY"):
        raise SystemExit("FAL_KEY is not set in environment. Export FAL_KEY or use --backend cuda.")
    import fal_client  # type: ignore

    start = time.monotonic()
    deadline = start + max_minutes * 60.0 if max_minutes > 0 else None
    receipts: list[dict] = []

    for i, job in enumerate(jobs, 1):
        if deadline and time.monotonic() >= deadline:
            print(f"[cutoff] Reached {max_minutes} min wall-clock cap before job {i}/{len(jobs)}.", flush=True)
            break
        dest = out_dir / job["filename"]
        if dest.exists() and dest.stat().st_size > 0:
            print(f"[skip] ({i}/{len(jobs)}) already exists: {dest.relative_to(out_dir)}", flush=True)
            continue

        lora_url = load_lora_url(job["deck"])
        t0 = time.monotonic()
        print(f"[fal {i}/{len(jobs)}] {job['filename']} (scale={job['lora_scale']}, {job['width']}x{job['height']})...", flush=True)
        result = fal_client.subscribe(
            "fal-ai/krea-2/turbo/lora",
            arguments={
                "prompt": job["prompt"],
                "loras": [{"path": lora_url, "scale": job["lora_scale"]}],
                "image_size": {"width": job["width"], "height": job["height"]},
                "num_inference_steps": job["steps"],
                "guidance_scale": job["cfg"],
                "seed": job["seed"],
            },
        )
        img_url = result["images"][0]["url"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(img_url) as resp:
            img_bytes = resp.read()
        dest.write_bytes(img_bytes)
        elapsed = round(time.monotonic() - t0, 2)
        rec = {
            **job,
            "backend": "fal-ai/krea-2/turbo/lora",
            "lora_url": lora_url,
            "elapsed_sec": elapsed,
            "sha256": sha256_bytes(img_bytes),
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        (dest.with_suffix(".json")).write_text(json.dumps(rec, indent=2) + "\n")
        receipts.append(rec)
        print(f"  -> wrote {dest} in {elapsed}s", flush=True)

    return receipts


def run_cuda_batch(jobs: list[dict], out_dir: Path, max_minutes: float, cpu_offload: bool) -> list[dict]:
    import torch  # type: ignore
    from diffusers import Krea2Pipeline  # type: ignore

    start = time.monotonic()
    deadline = start + max_minutes * 60.0 if max_minutes > 0 else None

    needed_decks = sorted({j["deck"] for j in jobs})
    flipped_paths: dict[str, Path] = {}
    for deck in needed_decks:
        raw_lora = ensure_local_lora(deck)
        flipped = raw_lora.with_name(f"{raw_lora.stem}_diffusers.safetensors")
        if not flipped.exists():
            print(f"[flip] Converting {raw_lora.name} -> {flipped.name} (transformer.blocks.*)", flush=True)
            flip_safetensors(raw_lora, flipped, "diffusers")
        flipped_paths[deck] = flipped

    print("[cuda] Loading krea/Krea-2-Turbo (bfloat16)...", flush=True)
    pipe = Krea2Pipeline.from_pretrained("krea/Krea-2-Turbo", torch_dtype=torch.bfloat16)
    for deck, path in flipped_paths.items():
        print(f"[cuda] Loading LoRA adapter '{deck}' from {path.name}...", flush=True)
        pipe.load_lora_weights(str(path.parent), weight_name=path.name, adapter_name=deck)

    if cpu_offload:
        pipe.enable_model_cpu_offload()
    else:
        pipe.to("cuda")

    receipts: list[dict] = []
    for i, job in enumerate(jobs, 1):
        if deadline and (time.monotonic() + 15.0) >= deadline:
            print(f"[cutoff] Stopping cleanly before {max_minutes} min cap at job {i}/{len(jobs)}.", flush=True)
            break
        dest = out_dir / job["filename"]
        if dest.exists() and dest.stat().st_size > 0:
            print(f"[skip] ({i}/{len(jobs)}) exists: {dest.relative_to(out_dir)}", flush=True)
            continue

        pipe.set_adapters([job["deck"]], adapter_weights=[job["lora_scale"]])
        gen = torch.Generator(device="cuda").manual_seed(job["seed"])
        t0 = time.monotonic()
        image = pipe(
            prompt=job["prompt"],
            width=job["width"],
            height=job["height"],
            num_inference_steps=job["steps"],
            guidance_scale=job["cfg"],
            generator=gen,
        ).images[0]
        dest.parent.mkdir(parents=True, exist_ok=True)
        image.save(dest)
        img_bytes = dest.read_bytes()
        elapsed = round(time.monotonic() - t0, 2)
        rec = {
            **job,
            "backend": "cuda:krea/Krea-2-Turbo",
            "lora_file": flipped_paths[job["deck"]].name,
            "elapsed_sec": elapsed,
            "sha256": sha256_bytes(img_bytes),
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        (dest.with_suffix(".json")).write_text(json.dumps(rec, indent=2) + "\n")
        receipts.append(rec)
        print(f"[cuda {i}/{len(jobs)}] {job['filename']} -> {elapsed}s", flush=True)

    return receipts


def zip_outputs(out_dir: Path) -> Path:
    bundle = out_dir.with_suffix(".zip")
    with zipfile.ZipFile(bundle, "w", compression=zipfile.ZIP_STORED) as zf:
        for file in sorted(out_dir.rglob("*")):
            if file.is_file():
                zf.write(file, file.relative_to(out_dir))
    print(f"[zip] Packaged {bundle} ({bundle.stat().st_size / (1024 * 1024):.1f} MB)", flush=True)
    return bundle


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--manifest", type=Path, default=MANIFEST_DEFAULT, help="Path to blitz_manifest.json.")
    parser.add_argument("--out", type=Path, default=OUT_DEFAULT, help="Output directory.")
    parser.add_argument("--backend", choices=("cuda", "fal"), default="cuda", help="Execution backend.")
    parser.add_argument("--deck", choices=("all", "cars", "people", "world"), default="all", help="Filter by deck.")
    parser.add_argument("--only", help="Comma-separated job IDs to run (e.g. car_taxi_checker,ppl_bouncer_tpose).")
    parser.add_argument("--seeds-per-item", type=int, help="Override variants/seeds generated per manifest item.")
    parser.add_argument("--lora-scale", type=float, help="Override LoRA scale (recommended: 1.0 - 1.3).")
    parser.add_argument("--size", type=int, help="Override square width/height.")
    parser.add_argument("--max-minutes", type=float, default=55.0, help="Hard wall-clock budget in minutes (0 = unlimited).")
    parser.add_argument("--cpu-offload", action="store_true", help="Enable model CPU offload (use on 12 GB RTX 4070 Super).")
    parser.add_argument("--zip", action="store_true", help="Bundle all outputs into renders/kolmogorov_blitz.zip when done.")
    parser.add_argument("--shutdown-on-finish", action="store_true", help="Run 'sudo shutdown -h now' after zipping (for rented 1-hr VMs).")
    parser.add_argument("--dry-run", action="store_true", help="Print expanded job plan and time/cost estimates without running.")
    args = parser.parse_args(argv)

    manifest = json.loads(args.manifest.read_text())
    only_ids = {s.strip() for s in args.only.split(",") if s.strip()} if args.only else None
    jobs = expand_jobs(
        manifest,
        deck_filter=args.deck,
        only_ids=only_ids,
        seeds_override=args.seeds_per_item,
        scale_override=args.lora_scale,
        size_override=args.size,
    )
    if not jobs:
        parser.error("No jobs matched your filters.")

    if args.dry_run:
        est_a100_min = round((len(jobs) * 2.5 + 180) / 60.0, 1)
        est_l4_min = round((len(jobs) * 6.5 + 180) / 60.0, 1)
        est_4070s_min = round((len(jobs) * 14.0 + 120) / 60.0, 1)
        print(json.dumps({
            "total_images": len(jobs),
            "decks": {d: sum(1 for j in jobs if j["deck"] == d) for d in ("cars", "people", "world")},
            "max_minutes_cap": args.max_minutes,
            "estimated_wall_minutes": {
                "gcp_a100_40gb": est_a100_min,
                "gcp_l4_24gb": est_l4_min,
                "win11_rtx_4070_super_12gb": est_4070s_min,
            },
            "sample_first_job": jobs[0],
        }, indent=2))
        return 0

    args.out.mkdir(parents=True, exist_ok=True)
    if args.backend == "fal":
        receipts = run_fal_batch(jobs, args.out, args.max_minutes)
    else:
        receipts = run_cuda_batch(jobs, args.out, args.max_minutes, args.cpu_offload)

    summary_path = args.out / "blitz_summary.json"
    summary_path.write_text(json.dumps({"completed": len(receipts), "receipts": receipts}, indent=2) + "\n")
    print(f"[done] Generated {len(receipts)} new images -> {args.out}", flush=True)

    if args.zip:
        zip_outputs(args.out)

    if args.shutdown_on_finish:
        print("[shutdown] Shutting down VM now so Hour 2 cannot bill...", flush=True)
        subprocess.run(["sudo", "shutdown", "-h", "now"], check=False)

    return 0


if __name__ == "__main__":
    sys.exit(main())
