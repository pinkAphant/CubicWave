#!/usr/bin/env python3
"""Lossless, zero-dependency key flipper for fal.ai Krea 2 LoRA .safetensors files.

Why this exists:
- `fal-ai/krea-2-trainer` writes PEFT keys starting with `base_model.model.blocks.*`.
- ComfyUI expects `diffusion_model.blocks.*` (otherwise it silently loads 0 keys!).
- Hugging Face Diffusers (`Krea2Pipeline`) expects `transformer.blocks.*`.

Because `.safetensors` stores an 8-byte uint64 header length + UTF-8 JSON header
followed by raw untouched BF16 tensor bytes, rewriting the JSON header keys is
100% bit-for-bit lossless, needs zero PyTorch/NumPy dependencies, and flips a
235 MB LoRA in ~0.05 seconds.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sqlite3
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LORAS_DIR = ROOT / "Kolmogorov-LoRA" / "local" / "loras"
MODELS_DIR = ROOT / "Kolmogorov-LoRA" / "local" / "models"

KNOWN_PREFIXES = (
    "base_model.model.diffusion_model.",
    "base_model.model.transformer.",
    "base_model.model.",
    "diffusion_model.",
    "transformer.",
)

TARGET_PREFIX = {
    "comfyui": "diffusion_model.",
    "diffusers": "transformer.",
    "fal": "base_model.model.",
}


def strip_known_prefix(key: str) -> str:
    for prefix in KNOWN_PREFIXES:
        if key.startswith(prefix):
            return key[len(prefix):]
    return key


def remap_key(key: str, target: str) -> str:
    if key == "__metadata__":
        return key
    target_prefix = TARGET_PREFIX[target]
    bare = strip_known_prefix(key)
    return f"{target_prefix}{bare}"


def read_safetensors_header(path: Path) -> tuple[dict, int]:
    with path.open("rb") as handle:
        raw_len = handle.read(8)
        if len(raw_len) != 8:
            raise ValueError(f"Not a valid .safetensors file (short header): {path}")
        header_len = struct.unpack("<Q", raw_len)[0]
        header_bytes = handle.read(header_len)
        if len(header_bytes) != header_len:
            raise ValueError(f"Truncated .safetensors header in {path}")
        return json.loads(header_bytes.decode("utf-8")), 8 + header_len


def flip_safetensors(src: Path, dst: Path, target: str) -> dict:
    if target not in TARGET_PREFIX:
        raise ValueError(f"Unknown target {target!r}; choose from {sorted(TARGET_PREFIX)}")
    header, payload_offset = read_safetensors_header(src)
    new_header: dict = {}
    remapped = 0

    for key, value in header.items():
        if key == "__metadata__":
            meta = dict(value) if isinstance(value, dict) else {}
            meta["flipped_target"] = target
            meta["flipped_prefix"] = TARGET_PREFIX[target]
            new_header["__metadata__"] = meta
            continue
        new_key = remap_key(key, target)
        if new_key != key:
            remapped += 1
        new_header[new_key] = value

    new_header_bytes = json.dumps(new_header, separators=(",", ":")).encode("utf-8")
    # Pad header to 8-byte alignment per safetensors spec recommendation
    pad = (8 - (len(new_header_bytes) % 8)) % 8
    if pad:
        new_header_bytes += b" " * pad

    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(dst.suffix + ".tmp")
    with src.open("rb") as reader, tmp.open("wb") as writer:
        reader.seek(payload_offset)
        writer.write(struct.pack("<Q", len(new_header_bytes)))
        writer.write(new_header_bytes)
        shutil.copyfileobj(reader, writer, length=16 * 1024 * 1024)
    tmp.replace(dst)

    sample_keys = [k for k in new_header.keys() if k != "__metadata__"][:3]
    return {
        "source": str(src),
        "output": str(dst),
        "target": target,
        "tensors": len(new_header) - (1 if "__metadata__" in new_header else 0),
        "remapped": remapped,
        "sample_keys": sample_keys,
    }


def inspect_safetensors(path: Path) -> dict:
    header, _ = read_safetensors_header(path)
    keys = [k for k in header.keys() if k != "__metadata__"]
    prefixes = sorted({k.split("blocks.")[0] for k in keys if "blocks." in k})
    return {
        "file": str(path),
        "tensors": len(keys),
        "detected_prefixes": prefixes,
        "metadata": header.get("__metadata__", {}),
        "sample_keys": keys[:5],
    }


def _build_bf16_to_f16_lut() -> list[int]:
    """Exact IEEE-754 BF16 -> FP16 uint16 lookup table (zero external deps)."""
    lut = [0] * 65536
    unpack_f = struct.unpack
    pack_e = struct.pack
    pack_I = struct.pack
    unpack_H = struct.unpack
    for b in range(65536):
        f32_bytes = pack_I("<I", b << 16)
        val = unpack_f("<f", f32_bytes)[0]
        try:
            lut[b] = unpack_H("<H", pack_e("<e", val))[0]
        except OverflowError:
            lut[b] = 0x7C00 if val > 0 else 0xFC00
    return lut


_BF16_TO_F16_LUT: list[int] | None = None


def bf16_bytes_to_f16_bytes(raw: bytes) -> bytes:
    """Convert raw little-endian BF16 tensor bytes to FP16 bytes."""
    try:
        import numpy as np  # type: ignore

        u16 = np.frombuffer(raw, dtype="<u2")
        f32 = (u16.astype(np.uint32) << 16).view(np.float32)
        return f32.astype("<f2").tobytes()
    except ImportError:
        import array

        global _BF16_TO_F16_LUT
        if _BF16_TO_F16_LUT is None:
            _BF16_TO_F16_LUT = _build_bf16_to_f16_lut()
        lut = _BF16_TO_F16_LUT
        arr = array.array("H")
        arr.frombytes(raw)
        if sys.byteorder != "little":
            arr.byteswap()
        out = array.array("H", (lut[v] for v in arr))
        if sys.byteorder != "little":
            out.byteswap()
        return out.tobytes()


def map_krea2_layer_to_drawthings(bare_layer: str) -> list[str]:
    """Map stripped Krea 2 layer name to Draw Things SQLite __dit__ tensor keys."""
    m = re.fullmatch(r"blocks\.(\d+)\.attn\.(gate|wk|wo|wq|wv)", bare_layer)
    if m:
        i, sub = m.group(1), m.group(2)
        submap = {"gate": "to_gate", "wk": "to_k", "wo": "to_out", "wq": "to_q", "wv": "to_v"}
        return [f"__dit__[t-{submap[sub]}-{i}-0]"]
    m = re.fullmatch(r"blocks\.(\d+)\.mlp\.(down|gate|up)", bare_layer)
    if m:
        i, sub = m.group(1), m.group(2)
        return [f"__dit__[t-{sub}-{i}-0]"]
    m = re.fullmatch(r"txtfusion\.(layerwise|refiner)_blocks\.(\d+)\.attn\.(gate|wk|wo|wq|wv)", bare_layer)
    if m:
        kind, i, sub = m.group(1), m.group(2), m.group(3)
        submap = {"gate": "to_gate", "wk": "to_k", "wo": "to_out", "wq": "to_q", "wv": "to_v"}
        return [f"__dit__[t-text_fusion_{kind}_attn_{submap[sub]}-{i}-0]"]
    m = re.fullmatch(r"txtfusion\.(layerwise|refiner)_blocks\.(\d+)\.mlp\.(down|gate|up)", bare_layer)
    if m:
        kind, i, sub = m.group(1), m.group(2), m.group(3)
        return [f"__dit__[t-text_fusion_{kind}_ff_{sub}-{i}-0]"]
    direct = {
        "first": ["__dit__[t-img_in-0-0]"],
        "last.linear": ["__dit__[t-final_linear-0-0]"],
        "tmlp.0": ["__dit__[t-time_embed_linear_1-0-0]"],
        "tmlp.2": ["__dit__[t-time_embed_linear_2-0-0]"],
        "tproj.1": [f"__dit__[t-time_mod_proj_{k}-0-0]" for k in range(6)],
        "txtmlp.1": ["__dit__[t-linear_1-0-0]"],
        "txtmlp.3": ["__dit__[t-linear_2-0-0]"],
        "txtfusion.projector": ["__dit__[t-text_fusion_projector-0-0]"],
    }
    if bare_layer in direct:
        return direct[bare_layer]
    raise KeyError(f"Unmapped Krea 2 LoRA layer: {bare_layer}")


def convert_to_drawthings_ckpt(src: Path, dst: Path) -> dict:
    """Pack a Krea 2 .safetensors LoRA into a Draw Things SQLite .ckpt sidecar (read-only on src)."""
    header, data_start = read_safetensors_header(src)
    layers = sorted({k.rsplit(".lora_", 1)[0] for k in header if k != "__metadata__"})
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp = dst.with_suffix(".ckpt.tmp")
    if tmp.exists():
        tmp.unlink()

    written = 0
    with src.open("rb") as reader:
        con = sqlite3.connect(str(tmp))
        con.execute(
            "CREATE TABLE tensors (name TEXT, type INTEGER, format INTEGER, datatype INTEGER, dim BLOB, data BLOB, PRIMARY KEY (name))"
        )
        for layer in layers:
            bare = strip_known_prefix(layer)
            targets = map_krea2_layer_to_drawthings(bare)
            info_a = header[layer + ".lora_A.weight"]
            info_b = header[layer + ".lora_B.weight"]

            reader.seek(data_start + info_a["data_offsets"][0])
            raw_a = reader.read(info_a["data_offsets"][1] - info_a["data_offsets"][0])
            reader.seek(data_start + info_b["data_offsets"][0])
            raw_b = reader.read(info_b["data_offsets"][1] - info_b["data_offsets"][0])

            f16_a = bf16_bytes_to_f16_bytes(raw_a)
            f16_b = bf16_bytes_to_f16_bytes(raw_b)

            n_split = len(targets)
            out_chunk = info_b["shape"][0] // n_split
            rank = info_b["shape"][1]
            row_bytes = out_chunk * rank * 2  # FP16 = 2 bytes

            dim_a = struct.pack("<12i", info_a["shape"][0], info_a["shape"][1], *([0] * 10))
            dim_b = struct.pack("<12i", out_chunk, rank, *([0] * 10))

            for idx, target in enumerate(targets):
                sub_b = f16_b[idx * row_bytes : (idx + 1) * row_bytes]
                con.execute(
                    "INSERT INTO tensors VALUES (?, ?, ?, ?, ?, ?)",
                    (target + "__down__", 1, 1, 131072, dim_a, f16_a),
                )
                con.execute(
                    "INSERT INTO tensors VALUES (?, ?, ?, ?, ?, ?)",
                    (target + "__up__", 1, 1, 131072, dim_b, sub_b),
                )
                written += 2
        con.commit()
        con.close()

    tmp.replace(dst)
    return {
        "source": str(src),
        "output": str(dst),
        "target": "drawthings",
        "source_layers": len(layers),
        "sqlite_tensors": written,
    }


def flip_all_local(
    loras_dir: Path = LORAS_DIR,
    targets: tuple[str, ...] = ("comfyui", "diffusers"),
    drawthings_dir: Path | None = None,
) -> list[dict]:
    sources = [
        p for p in sorted(loras_dir.glob("kolmogorov_*.safetensors"))
        if not any(p.stem.endswith(f"_{t}") for t in TARGET_PREFIX)
    ]
    if not sources:
        raise FileNotFoundError(f"No base kolmogorov_*.safetensors found in {loras_dir}")
    reports = []
    for src in sources:
        for target in targets:
            if target == "drawthings":
                out_dir = drawthings_dir or MODELS_DIR
                dst = out_dir / f"{src.stem}.ckpt"
                reports.append(convert_to_drawthings_ckpt(src, dst))
            else:
                dst = src.with_name(f"{src.stem}_{target}.safetensors")
                reports.append(flip_safetensors(src, dst, target))
    return reports


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("input", nargs="?", type=Path, help="Input .safetensors file to inspect or flip.")
    parser.add_argument("-o", "--output", type=Path, help="Output .safetensors path.")
    parser.add_argument(
        "-t",
        "--target",
        choices=sorted((*TARGET_PREFIX.keys(), "drawthings")),
        default="comfyui",
        help="Target convention (comfyui, diffusers, fal, or drawthings SQLite .ckpt).",
    )
    parser.add_argument("--inspect", action="store_true", help="Inspect header prefixes and tensor count without writing.")
    parser.add_argument(
        "--all",
        action="store_true",
        help="Flip all Kolmogorov-LoRA/local/loras/kolmogorov_*.safetensors to _comfyui, _diffusers, and Draw Things .ckpt.",
    )
    args = parser.parse_args(argv)

    if args.all:
        reports = flip_all_local(targets=("comfyui", "diffusers", "drawthings"))
        print(json.dumps(reports, indent=2))
        return 0

    if not args.input:
        parser.error("Provide an input .safetensors path, or pass --all.")

    if args.inspect:
        print(json.dumps(inspect_safetensors(args.input), indent=2))
        return 0

    if args.target == "drawthings":
        output = args.output or (MODELS_DIR / f"{args.input.stem}.ckpt")
        report = convert_to_drawthings_ckpt(args.input, output)
        print(json.dumps(report, indent=2))
        return 0

    output = args.output or args.input.with_name(f"{args.input.stem}_{args.target}.safetensors")
    report = flip_safetensors(args.input, output, args.target)
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
