#!/usr/bin/env python3
"""Run CubicWave's paid Kolmogorov Krea 2 LoRAs locally with Draw Things."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shlex
import subprocess
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.flip_krea2_lora import convert_to_drawthings_ckpt  # noqa: E402

KOLMOGOROV_DIR = ROOT / "Kolmogorov-LoRA"
LOCAL_DIR = KOLMOGOROV_DIR / "local"
CLI = LOCAL_DIR / "bin" / "draw-things-cli"
MODELS_DIR = LOCAL_DIR / "models"
LORAS_DIR = LOCAL_DIR / "loras"
PRESETS_FILE = KOLMOGOROV_DIR / "presets.json"
RECEIPTS_DIR = ROOT / "renders" / "kolmogorov" / "receipts"
DECK_TO_FILE = {
    "world": "kolmogorov_architecture.safetensors",
    "people": "kolmogorov_people.safetensors",
    "cars": "kolmogorov_vehicles.safetensors",
}
RESULT_TO_FILE = {
    "landscape": "kolmogorov_architecture.safetensors",
    "person": "kolmogorov_people.safetensors",
    "vehicle": "kolmogorov_vehicles.safetensors",
}


def resolve_lora(deck: str) -> Path:
    """Return the subject-specific paid weight for a Style Studio deck."""
    if deck not in DECK_TO_FILE:
        raise ValueError(f"Unknown deck {deck!r}; choose world, people, cars.")
    return LORAS_DIR / DECK_TO_FILE[deck]


def load_presets(path: Path = PRESETS_FILE) -> dict:
    return json.loads(path.read_text())


def get_preset(config: dict, name: str) -> dict:
    presets = config.get("presets", {})
    if name not in presets:
        choices = ", ".join(sorted(presets))
        raise ValueError(f"Unknown preset {name!r}; available: {choices}")
    preset = dict(presets[name])
    preset["name"] = name
    return preset


def build_command(
    config: dict,
    preset: dict,
    output: Path,
    prompt: str | None = None,
    *,
    width: int | None = None,
    height: int | None = None,
    seed: int | None = None,
    steps: int | None = None,
    lora_weight: float | None = None,
) -> list[str]:
    """Construct an explicitly local, deterministic Draw Things invocation."""
    defaults = config["defaults"]
    lora = resolve_lora(preset["deck"])
    resolved_weight = float(
        lora_weight if lora_weight is not None else preset.get("lora_weight", defaults["lora_weight"])
    )
    resolved_width = int(width if width is not None else preset.get("width", defaults["width"]))
    resolved_height = int(height if height is not None else preset.get("height", defaults["height"]))
    resolved_steps = int(steps if steps is not None else preset.get("steps", defaults["steps"]))
    resolved_seed = int(seed if seed is not None else preset["seed"])
    override = {
        "loras": [{
            "file": f"{lora.stem}.ckpt",
            "name": lora.stem,
            "prefix": "",
            "version": "krea_2",
            "weight": resolved_weight,
        }]
    }
    return [
        str(CLI),
        "generate",
        "--local",
        "--disable-preview",
        "--models-dir", str(MODELS_DIR.resolve()),
        "--model", config["model"],
        "--prompt", prompt if prompt is not None else preset["prompt"],
        "--steps", str(resolved_steps),
        "--cfg", str(preset.get("cfg", defaults["cfg"])),
        "--width", str(resolved_width),
        "--height", str(resolved_height),
        "--seed", str(resolved_seed),
        "--config-json", json.dumps(override, separators=(",", ":")),
        "--output", str(output.resolve()),
    ]


def link_loras(models_dir: Path = MODELS_DIR, loras_dir: Path = LORAS_DIR) -> int:
    """Expose the paid weights under Draw Things' model directory using links."""
    models_dir.mkdir(parents=True, exist_ok=True)
    linked = 0
    for filename in DECK_TO_FILE.values():
        source = loras_dir / filename
        if not source.exists():
            continue
        destination = models_dir / filename
        relative_source = os.path.relpath(source, models_dir)
        if destination.is_symlink():
            if os.readlink(destination) == relative_source:
                linked += 1
                continue
            destination.unlink()
        elif destination.exists():
            linked += 1
            continue
        destination.symlink_to(relative_source)
        linked += 1
    return linked


def ensure_drawthings_loras(models_dir: Path = MODELS_DIR, loras_dir: Path = LORAS_DIR) -> int:
    """Ensure Draw Things SQLite .ckpt LoRA sidecars exist alongside untouched paid .safetensors."""
    models_dir.mkdir(parents=True, exist_ok=True)
    ready = 0
    for filename in DECK_TO_FILE.values():
        source = loras_dir / filename
        if not source.exists():
            continue
        ckpt_dest = models_dir / f"{source.stem}.ckpt"
        if not ckpt_dest.exists() or ckpt_dest.stat().st_size < 1024 * 1024:
            print(f"[lora-ckpt] Building Draw Things sidecar {ckpt_dest.name} from {source.name}...", flush=True)
            convert_to_drawthings_ckpt(source, ckpt_dest)
        ready += 1
    return ready


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _download_weights() -> None:
    LORAS_DIR.mkdir(parents=True, exist_ok=True)
    for result_name, output_name in RESULT_TO_FILE.items():
        result_path = KOLMOGOROV_DIR / "weights" / f"{result_name}-1000steps-1024.result.json"
        result = json.loads(result_path.read_text())
        artifact = result["result"]["lora_file"]
        destination = LORAS_DIR / output_name
        if destination.exists() and destination.stat().st_size == artifact["file_size"]:
            print(f"READY {destination.relative_to(ROOT)}")
            continue
        partial = destination.with_suffix(".part")
        print(f"DOWNLOAD {result_name} -> {destination.relative_to(ROOT)}", flush=True)
        urllib.request.urlretrieve(artifact["url"], partial)
        if partial.stat().st_size != artifact["file_size"]:
            raise RuntimeError(f"Size mismatch for {result_name}: {partial.stat().st_size}")
        partial.replace(destination)
    link_loras()


def _doctor(config: dict) -> int:
    expected_files = {
        "cli": CLI,
        "architecture_lora": resolve_lora("world"),
        "people_lora": resolve_lora("people"),
        "vehicle_lora": resolve_lora("cars"),
        "base_model": MODELS_DIR / config["model"],
        "text_encoder": MODELS_DIR / "qwen_3_vl_4b_q8p.ckpt",
        "vae": MODELS_DIR / "qwen_image_vae_f16.ckpt",
    }
    checks = {
        name: {"path": str(path.relative_to(ROOT)), "ready": path.exists()}
        for name, path in expected_files.items()
    }
    print(json.dumps({"ready": all(item["ready"] for item in checks.values()), "checks": checks}, indent=2))
    return 0 if all(item["ready"] for item in checks.values()) else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("doctor", help="Check the CLI, base model, and three LoRAs.")
    subparsers.add_parser("download-weights", help="Download missing paid LoRAs from their training receipts.")
    subparsers.add_parser("ensure-model", help="Download Krea 2 Turbo and its companions.")
    generate = subparsers.add_parser("generate", help="Generate one local image from a preset.")
    generate.add_argument("preset", help="Preset name from Kolmogorov-LoRA/presets.json.")
    generate.add_argument("--prompt", help="Replace the preset prompt while retaining model and seed settings.")
    generate.add_argument("--size", type=int, help="Square resolution shortcut (sets both --width and --height).")
    generate.add_argument("--width", type=int, help="Override output width in pixels.")
    generate.add_argument("--height", type=int, help="Override output height in pixels.")
    generate.add_argument("--seed", type=int, help="Override deterministic seed.")
    generate.add_argument("--steps", type=int, help="Override sampling steps.")
    generate.add_argument("--lora-weight", type=float, help="Override LoRA weight.")
    generate.add_argument("--output", type=Path, required=True, help="PNG output path.")
    generate.add_argument("--receipt", type=Path, help="JSON receipt path; defaults beside renders/kolmogorov/receipts.")
    args = parser.parse_args(argv)
    config = load_presets()

    if args.command == "doctor":
        return _doctor(config)
    if args.command == "download-weights":
        _download_weights()
        return 0
    if args.command == "ensure-model":
        command = [str(CLI), "models", "ensure", "--models-dir", str(MODELS_DIR), "--model", config["model"]]
        return subprocess.run(command, cwd=ROOT).returncode

    try:
        preset = get_preset(config, args.preset)
    except ValueError as error:
        parser.error(str(error))
    if not CLI.exists():
        parser.error(f"Draw Things CLI is missing: {CLI}")
    missing = [str(resolve_lora(deck)) for deck in ("world", "people", "cars") if not resolve_lora(deck).exists()]
    if missing:
        parser.error("Paid LoRAs are missing; run download-weights first: " + ", ".join(missing))
    link_loras()
    ensure_drawthings_loras()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    width = args.width if args.width is not None else args.size
    height = args.height if args.height is not None else args.size
    command = build_command(
        config,
        preset,
        args.output,
        args.prompt,
        width=width,
        height=height,
        seed=args.seed,
        steps=args.steps,
        lora_weight=args.lora_weight,
    )
    print(shlex.join(command), flush=True)
    completed = subprocess.run(command, cwd=ROOT)
    if completed.returncode != 0:
        return completed.returncode
    if not args.output.exists():
        raise RuntimeError(f"Draw Things completed without writing {args.output}")
    defaults = config["defaults"]
    prompt = args.prompt if args.prompt is not None else preset["prompt"]
    receipt = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "preset": preset["name"],
        "deck": preset["deck"],
        "model": config["model"],
        "lora": resolve_lora(preset["deck"]).name,
        "lora_weight": float(
            args.lora_weight if args.lora_weight is not None else preset.get("lora_weight", defaults["lora_weight"])
        ),
        "width": int(width if width is not None else preset.get("width", defaults["width"])),
        "height": int(height if height is not None else preset.get("height", defaults["height"])),
        "steps": int(args.steps if args.steps is not None else preset.get("steps", defaults["steps"])),
        "seed": int(args.seed if args.seed is not None else preset["seed"]),
        "prompt": prompt,
        "output": str(args.output.resolve().relative_to(ROOT)),
        "sha256": sha256_file(args.output),
        "command": command,
    }
    receipt_path = args.receipt or RECEIPTS_DIR / f"{args.output.stem}.json"
    receipt_path.parent.mkdir(parents=True, exist_ok=True)
    receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
    print(f"IMAGE {args.output.resolve()}")
    print(f"RECEIPT {receipt_path.resolve()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
