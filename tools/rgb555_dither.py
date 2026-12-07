#!/usr/bin/env python3
"""PS2 / Dreamcast++ RGB555 hardware quantization + ordered Bayer dither + pixel-snap.

Zero-dependency PNG post-processor (uses Pillow when available, or pure Python zlib/struct PNG I/O
so it works under EVERY Python interpreter on macOS/Windows/Linux).

Produces authentic gritty 5th/6th-gen hardware output:
- Optional nearest-neighbor pixel-snap downsample -> upsample (e.g. 256x256 -> 512x512)
- Grungy contrast / shadow crush curve
- Ordered 4x4 or 8x8 Bayer matrix threshold dithering prior to 5-bit/channel RGB555 quantization
  (exact 32 levels per channel: `v5 = clamp(0..31)`, expanded back to 8-bit `(v5 << 3) | (v5 >> 2)`).
"""

from __future__ import annotations

import argparse
import struct
import sys
import zlib
from pathlib import Path

BAYER_4X4 = (
    (0, 8, 2, 10),
    (12, 4, 14, 6),
    (3, 11, 1, 9),
    (15, 7, 13, 5),
)

BAYER_8X8 = tuple(
    tuple(
        4 * BAYER_4X4[y % 4][x % 4] + BAYER_4X4[y // 4][x // 4]
        for x in range(8)
    )
    for y in range(8)
)


def _png_chunk(chunk_type: bytes, data: bytes) -> bytes:
    crc = zlib.crc32(chunk_type)
    crc = zlib.crc32(data, crc) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk_type + data + struct.pack(">I", crc)


def read_rgb_png(path: Path) -> tuple[int, int, bytearray]:
    """Read an RGB/RGBA PNG into a contiguous RGB bytearray (width * height * 3)."""
    try:
        from PIL import Image  # type: ignore

        with Image.open(path) as im:
            rgb = im.convert("RGB")
            w, h = rgb.size
            return w, h, bytearray(rgb.tobytes())
    except ImportError:
        pass

    raw = path.read_bytes()
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG file: {path}")
    pos = 8
    width = height = bit_depth = color_type = 0
    idat = bytearray()
    while pos < len(raw):
        length = struct.unpack(">I", raw[pos : pos + 4])[0]
        ctype = raw[pos + 4 : pos + 8]
        cdata = raw[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type, comp, filt, interlace = struct.unpack(">IIBBBBB", cdata)
            if bit_depth != 8 or color_type not in (2, 6) or interlace != 0:
                raise ValueError(f"Unsupported PNG format without Pillow (depth={bit_depth}, color={color_type})")
        elif ctype == b"IDAT":
            idat.extend(cdata)
        elif ctype == b"IEND":
            break

    bpp = 3 if color_type == 2 else 4
    stride = width * bpp
    decompressed = zlib.decompress(bytes(idat))
    recon = bytearray(height * stride)
    src_pos = 0
    for y in range(height):
        ftype = decompressed[src_pos]
        src_pos += 1
        row_start = y * stride
        prev_start = (y - 1) * stride
        for x in range(stride):
            val = decompressed[src_pos + x]
            a = recon[row_start + x - bpp] if x >= bpp else 0
            b = recon[prev_start + x] if y > 0 else 0
            c = recon[prev_start + x - bpp] if (x >= bpp and y > 0) else 0
            if ftype == 0:
                out = val
            elif ftype == 1:
                out = (val + a) & 0xFF
            elif ftype == 2:
                out = (val + b) & 0xFF
            elif ftype == 3:
                out = (val + ((a + b) >> 1)) & 0xFF
            elif ftype == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                out = (val + pr) & 0xFF
            else:
                raise ValueError(f"Unknown PNG filter {ftype}")
            recon[row_start + x] = out
        src_pos += stride

    if bpp == 3:
        return width, height, recon
    rgb_out = bytearray(width * height * 3)
    j = 0
    for i in range(0, len(recon), 4):
        rgb_out[j : j + 3] = recon[i : i + 3]
        j += 3
    return width, height, rgb_out


def write_rgb_png(path: Path, width: int, height: int, rgb: bytes | bytearray) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        from PIL import Image  # type: ignore

        im = Image.frombytes("RGB", (width, height), bytes(rgb))
        im.save(path, "PNG", optimize=True)
        return
    except ImportError:
        pass

    stride = width * 3
    raw_rows = bytearray()
    for y in range(height):
        raw_rows.append(0)
        raw_rows.extend(rgb[y * stride : (y + 1) * stride])
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    compressed = zlib.compress(bytes(raw_rows), level=6)
    png = b"\x89PNG\r\n\x1a\n" + _png_chunk(b"IHDR", ihdr) + _png_chunk(b"IDAT", compressed) + _png_chunk(b"IEND", b"")
    path.write_bytes(png)


def dither_rgb555(
    width: int,
    height: int,
    rgb: bytearray,
    *,
    pixel_step: int = 1,
    dither_strength: float = 8.25,
    grunge_contrast: float = 1.0,
    shadow_crush: float = 0.0,
    matrix_size: int = 4,
    bits_per_channel: int = 5,
) -> bytearray:
    """Apply nearest-neighbor pixel-snap, grunge curve, ordered Bayer dither, and RGB555/RGB444 crush."""
    out = bytearray(len(rgb))
    matrix = BAYER_8X8 if matrix_size == 8 else BAYER_4X4
    m_dim = 8 if matrix_size == 8 else 4
    m_norm = float(m_dim * m_dim)

    levels = (1 << bits_per_channel) - 1  # 31 for 5-bit RGB555, 15 for extra-crunchy RGB444
    step = max(1, int(pixel_step))

    # Precompute grunge curve LUT (0..255 -> float)
    curve = [0.0] * 256
    for v in range(256):
        shifted = v - shadow_crush
        centered = (shifted - 128.0) * grunge_contrast + 128.0
        # Slight warm/gritty highlight roll-off
        if centered < 0.0:
            centered = 0.0
        elif centered > 255.0:
            centered = 255.0
        curve[v] = centered

    # Precompute quantized -> 8-bit expansion LUT
    expand = [int(round((q * 255.0) / levels)) for q in range(levels + 1)]
    scale_to_q = levels / 255.0

    for y in range(height):
        sy = (y // step) * step
        bayer_row = matrix[(y // step) % m_dim]
        row_off = y * width * 3
        src_row_off = sy * width * 3
        for x in range(width):
            sx = (x // step) * step
            src_idx = src_row_off + sx * 3
            dst_idx = row_off + x * 3
            # Centered Bayer threshold in [-0.5, +0.5] * dither_strength
            b_val = ((bayer_row[(x // step) % m_dim] + 0.5) / m_norm - 0.5) * dither_strength

            for c in range(3):
                v = curve[rgb[src_idx + c]] + b_val
                if v <= 0.0:
                    q = 0
                elif v >= 255.0:
                    q = levels
                else:
                    q = int(v * scale_to_q + 0.5)
                    if q > levels:
                        q = levels
                out[dst_idx + c] = expand[q]
    return out


def process_image(
    source: Path,
    dest: Path,
    *,
    pixel_step: int = 1,
    dither_strength: float = 8.25,
    grunge_contrast: float = 1.0,
    shadow_crush: float = 0.0,
    matrix_size: int = 4,
    bits_per_channel: int = 5,
) -> dict:
    w, h, rgb = read_rgb_png(source)
    dithered = dither_rgb555(
        w,
        h,
        rgb,
        pixel_step=pixel_step,
        dither_strength=dither_strength,
        grunge_contrast=grunge_contrast,
        shadow_crush=shadow_crush,
        matrix_size=matrix_size,
        bits_per_channel=bits_per_channel,
    )
    write_rgb_png(dest, w, h, dithered)
    return {
        "source": str(source),
        "output": str(dest),
        "width": w,
        "height": h,
        "pixel_step": pixel_step,
        "dither_strength": dither_strength,
        "bits_per_channel": bits_per_channel,
        "matrix_size": matrix_size,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Input PNG.")
    parser.add_argument("output", type=Path, help="Output dithered RGB555 PNG.")
    parser.add_argument("--pixel-step", type=int, default=1, help="Pixel-snap block size (1=native, 2=256->512 crunchy).")
    parser.add_argument("--strength", type=float, default=8.25, help="Bayer dither amplitude in 8-bit levels.")
    parser.add_argument("--contrast", type=float, default=1.0, help="Contrast multiplier (1.0 = neutral, no darkening).")
    parser.add_argument("--crush", type=float, default=0.0, help="Shadow black-point crush (0.0 = neutral, no darkening).")
    parser.add_argument("--matrix", type=int, choices=(4, 8), default=4, help="Bayer matrix size (4 or 8).")
    parser.add_argument("--bits", type=int, choices=(4, 5), default=5, help="Bits per RGB channel (5=RGB555, 4=extra-hell RGB444).")
    args = parser.parse_args(argv)
    info = process_image(
        args.source,
        args.output,
        pixel_step=args.pixel_step,
        dither_strength=args.strength,
        grunge_contrast=args.contrast,
        shadow_crush=args.crush,
        matrix_size=args.matrix,
        bits_per_channel=args.bits,
    )
    print(f"DITHER {info['output']} ({info['width']}x{info['height']}, RGB{args.bits}{args.bits}{args.bits}, step={args.pixel_step})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
