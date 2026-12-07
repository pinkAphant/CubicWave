#!/usr/bin/env python3
"""Finish Kolmogorov generations as seamless Sand3D material tiles."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def make_tile(source: Path, output: Path, size: int = 512, provenance: dict | None = None) -> dict:
    """Create a seamless mirrored tile and record its Sand3D sampling contract."""
    if size < 64 or size > 2048 or size % 2:
        raise ValueError("size must be an even number between 64 and 2048")
    if not source.is_file():
        raise FileNotFoundError(source)

    with Image.open(source) as opened:
        image = opened.convert("RGB")
        width, height = image.size
        side = min(width, height)
        left = (width - side) // 2
        top = (height - side) // 2
        image = image.crop((left, top, left + side, top + side))
        image = image.resize((size // 2, size // 2), Image.Resampling.LANCZOS)

        tile = Image.new("RGB", (size, size))
        tile.paste(image, (0, 0))
        tile.paste(image.transpose(Image.Transpose.FLIP_LEFT_RIGHT), (size // 2, 0))
        tile.paste(image.transpose(Image.Transpose.FLIP_TOP_BOTTOM), (0, size // 2))
        tile.paste(
            image.transpose(Image.Transpose.FLIP_LEFT_RIGHT).transpose(Image.Transpose.FLIP_TOP_BOTTOM),
            (size // 2, size // 2),
        )

    output.parent.mkdir(parents=True, exist_ok=True)
    tile.save(output, "PNG", optimize=True)
    try:
        source_name = str(source.resolve().relative_to(ROOT))
    except ValueError:
        source_name = str(source.resolve())
    record = dict(provenance or {})
    record.update({
        "output": output.name,
        "source": source_name,
        "source_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        "size": size,
        "texel_density": "512 px per metre",
        "sampler": "nearest",
        "wrap": "REPEAT",
        "aesthetic": "Kolmogorov",
        "seam_method": "mirrored-quadrants",
    })
    manifest_path = output.parent / "manifest.json"
    manifest = json.loads(manifest_path.read_text()) if manifest_path.exists() else {"textures": []}
    manifest["textures"] = [item for item in manifest["textures"] if item.get("output") != output.name]
    manifest["textures"].append(record)
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Approved Kolmogorov source image.")
    parser.add_argument("output", type=Path, help="Destination PNG tile.")
    parser.add_argument("--size", type=int, default=512, help="Square tile size, 64 to 2048 pixels.")
    parser.add_argument("--receipt", type=Path, help="Generation receipt whose LoRA, prompt, model, and seed to preserve.")
    args = parser.parse_args()
    provenance = {}
    if args.receipt:
        receipt = json.loads(args.receipt.read_text())
        provenance = {key: receipt[key] for key in ("model", "lora", "lora_weight", "seed", "prompt") if key in receipt}
    record = make_tile(args.source, args.output, args.size, provenance)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()
