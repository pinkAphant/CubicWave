#!/usr/bin/env python3
"""Generate WO-C12-012 deterministic procedural urban material packs.

The local Kolmogorov pipeline is inspected and reported, but this fallback never
claims LoRA inference. Every pattern is periodic, surface-only, and point-sampled.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import struct
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SOURCE_ROOT = ROOT / "renders" / "kolmogorov" / "urban-expansion"
TILE_ROOT = ROOT / "out" / "textures" / "kolmogorov" / "urban-expansion"
DELIVERY_ROOT = ROOT / "delivery" / "urban-skins"
SIZE = 512
TEXEL_DENSITY = 512

PACKS = {
    "rust-long-drive": "Rust / Long Drive",
    "urban-hotel-tower": "Urban / hotel / tower",
    "cold-marine-civic": "Cold / marine / civic",
}

VARIANTS = (
    {
        "id": "fresh",
        "wear": 0.15,
        "brightness": 1.06,
        "saturation": 1.06,
        "gain": (1.05, 1.03, 0.98),
    },
    {
        "id": "weathered",
        "wear": 0.55,
        "brightness": 0.94,
        "saturation": 0.88,
        "gain": (0.96, 1.00, 1.05),
    },
    {
        "id": "derelict",
        "wear": 0.90,
        "brightness": 0.80,
        "saturation": 0.70,
        "gain": (1.03, 0.92, 0.83),
    },
)


@dataclass(frozen=True)
class MaterialSpec:
    pack: str
    name: str
    kind: str
    color: tuple[int, int, int]


def _material(pack: str, name: str, kind: str, color: tuple[int, int, int]) -> MaterialSpec:
    return MaterialSpec(pack, name, kind, color)


MATERIALS = (
    _material("rust-long-drive", "weathered_clapboard", "clapboard", (151, 157, 126)),
    _material("rust-long-drive", "plywood", "plywood", (177, 137, 84)),
    _material("rust-long-drive", "rusted_corrugated_steel", "corrugated", (108, 126, 124)),
    _material("rust-long-drive", "rough_fieldstone", "fieldstone", (119, 113, 96)),
    _material("rust-long-drive", "cracked_stucco", "stucco", (190, 174, 143)),
    _material("rust-long-drive", "sun_bleached_asphalt", "asphalt", (91, 88, 80)),
    _material("rust-long-drive", "worn_diner_enamel", "enamel", (90, 157, 151)),
    _material("urban-hotel-tower", "pale_precast", "precast", (190, 193, 187)),
    _material("urban-hotel-tower", "dark_brick", "brick", (91, 61, 55)),
    _material("urban-hotel-tower", "brushed_aluminum", "brushed", (158, 169, 174)),
    _material("urban-hotel-tower", "blue_green_glazing", "glazing", (53, 119, 132)),
    _material("urban-hotel-tower", "stone_lobby_tile", "lobby_tile", (157, 151, 137)),
    _material("urban-hotel-tower", "warm_hotel_wood", "hotel_wood", (132, 83, 48)),
    _material("urban-hotel-tower", "chain_hotel_accent", "hotel_accent", (43, 107, 111)),
    _material("cold-marine-civic", "layered_ice_blocks", "ice_blocks", (158, 205, 218)),
    _material("cold-marine-civic", "packed_snow", "snow", (222, 231, 232)),
    _material("cold-marine-civic", "wet_dock_timber", "dock_timber", (83, 78, 62)),
    _material("cold-marine-civic", "galvanized_steel", "galvanized", (145, 158, 162)),
    _material("cold-marine-civic", "bridge_concrete", "bridge_concrete", (137, 143, 139)),
    _material("cold-marine-civic", "bleacher_aluminum", "bleacher", (157, 167, 169)),
    _material("cold-marine-civic", "court_paint", "court_paint", (53, 114, 105)),
)

MATERIAL_BY_NAME = {item.name: item for item in MATERIALS}

FAMILIES = {
    "shack": {
        "source": "wall_clapboard_cream_3x3.glb",
        "assignments": {
            "walls": "weathered_clapboard",
            "roof": "rusted_corrugated_steel",
            "foundation": "rough_fieldstone",
        },
    },
    "house": {
        "source": "wall_stucco_pastel_3x3.glb",
        "assignments": {
            "walls": "cracked_stucco",
            "trim": "weathered_clapboard",
            "roof": "rusted_corrugated_steel",
        },
    },
    "shop": {
        "source": "wall_shopfront_open_3x3.glb",
        "assignments": {
            "walls": "dark_brick",
            "accent": "worn_diner_enamel",
            "service": "rusted_corrugated_steel",
        },
    },
    "warehouse": {
        "source": "wall_corrugated_steel_3x3.glb",
        "assignments": {
            "walls": "rusted_corrugated_steel",
            "roof": "galvanized_steel",
            "slab": "bridge_concrete",
        },
    },
    "hotel": {
        "source": "wall_marquee_lobby_3x3.glb",
        "assignments": {
            "walls": "pale_precast",
            "glazing": "blue_green_glazing",
            "lobby_floor": "stone_lobby_tile",
            "woodwork": "warm_hotel_wood",
            "accent": "chain_hotel_accent",
        },
    },
    "bridge": {
        "source": "bridge_rope_plank_3x3.glb",
        "assignments": {
            "deck": "wet_dock_timber",
            "structure": "galvanized_steel",
            "approach": "bridge_concrete",
        },
    },
}


def materials_for_pack(pack: str) -> tuple[MaterialSpec, ...]:
    return tuple(item for item in MATERIALS if item.pack == pack)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def relative(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def material_seed(spec: MaterialSpec) -> int:
    identity = f"WO-C12-012/{spec.pack}/{spec.name}".encode()
    return int.from_bytes(hashlib.sha256(identity).digest()[:4], "big")


def lora_status() -> dict:
    required = {
        "cli": "Kolmogorov-LoRA/local/bin/draw-things-cli",
        "architecture_lora": "Kolmogorov-LoRA/local/loras/kolmogorov_architecture.safetensors",
        "base_model": "Kolmogorov-LoRA/local/models/krea_2_turbo_q6p.ckpt",
        "text_encoder": "Kolmogorov-LoRA/local/models/qwen_3_vl_4b_q8p.ckpt",
        "vae": "Kolmogorov-LoRA/local/models/qwen_image_vae_f16.ckpt",
    }
    checks = {name: {"path": path, "ready": (ROOT / path).is_file()} for name, path in required.items()}
    missing = [name for name, check in checks.items() if not check["ready"]]
    return {
        "ready": not missing,
        "checks": checks,
        "missing": missing,
        "fallback": "deterministic-procedural",
        "reason": "local LoRA pipeline incomplete" if missing else "procedural generator explicitly selected",
    }


def _axis(size: int) -> np.ndarray:
    return np.linspace(0.0, 1.0, size, dtype=np.float64)


def _noise(u: np.ndarray, v: np.ndarray, cells: tuple[int, int], seed: int) -> np.ndarray:
    """Smooth periodic value noise with exactly matching parameter endpoints."""
    cx, cy = cells
    rng = np.random.default_rng(np.random.SeedSequence([seed, cx, cy]))
    grid = rng.random((cy, cx), dtype=np.float64)
    x = u * cx
    y = v * cy
    ix = np.floor(x).astype(np.int64)
    iy = np.floor(y).astype(np.int64)
    fx = x - ix
    fy = y - iy
    sx = fx * fx * (3.0 - 2.0 * fx)
    sy = fy * fy * (3.0 - 2.0 * fy)
    x0 = ix % cx
    x1 = (ix + 1) % cx
    y0 = iy % cy
    y1 = (iy + 1) % cy
    a = grid[y0, x0] * (1.0 - sx) + grid[y0, x1] * sx
    b = grid[y1, x0] * (1.0 - sx) + grid[y1, x1] * sx
    return a * (1.0 - sy) + b * sy


def _voronoi(u: np.ndarray, v: np.ndarray, cells: int, seed: int) -> tuple[np.ndarray, np.ndarray]:
    """Periodic cellular distance and stable cell shade, including both seams."""
    rng = np.random.default_rng(np.random.SeedSequence([seed, cells, 917]))
    points = 0.12 + 0.76 * rng.random((cells, cells, 2), dtype=np.float64)
    shades = rng.random((cells, cells), dtype=np.float64)
    x = u * cells
    y = v * cells
    bx = np.floor(x)
    by = np.floor(y)
    best = np.full(u.shape, np.inf)
    second = np.full(u.shape, np.inf)
    cell_shade = np.zeros(u.shape)
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            ix = (bx + ox).astype(np.int64) % cells
            iy = (by + oy).astype(np.int64) % cells
            px = bx + ox + points[iy, ix, 0]
            py = by + oy + points[iy, ix, 1]
            distance = (x - px) ** 2 + (y - py) ** 2
            closer = distance < best
            second = np.where(closer, best, np.minimum(second, distance))
            cell_shade = np.where(closer, shades[iy, ix], cell_shade)
            best = np.minimum(best, distance)
    return np.sqrt(second) - np.sqrt(best), cell_shade


def _hash01(x: np.ndarray, y: np.ndarray, seed: int) -> np.ndarray:
    ux = np.asarray(x, dtype=np.uint64)
    uy = np.asarray(y, dtype=np.uint64)
    value = ux * np.uint64(0x9E3779B185EBCA87) ^ uy * np.uint64(0xC2B2AE3D27D4EB4F)
    value ^= np.uint64(seed)
    value ^= value >> np.uint64(30)
    value *= np.uint64(0xBF58476D1CE4E5B9)
    value ^= value >> np.uint64(27)
    value *= np.uint64(0x94D049BB133111EB)
    value ^= value >> np.uint64(31)
    return (value & np.uint64(0xFFFFFF)).astype(np.float64) / float(0xFFFFFF)


def _solid(color: tuple[int, int, int], shape: tuple[int, ...]) -> np.ndarray:
    return np.zeros(shape + (3,), dtype=np.float64) + np.asarray(color, dtype=np.float64) / 255.0


def _blend(base: np.ndarray, color: tuple[int, int, int], mask: np.ndarray) -> np.ndarray:
    amount = np.clip(mask, 0.0, 1.0)[..., None]
    target = np.asarray(color, dtype=np.float64) / 255.0
    return base * (1.0 - amount) + target * amount


def _brick_fields(u: np.ndarray, v: np.ndarray, columns: int, rows: int, seed: int):
    row = np.floor(v * rows).astype(np.int64) % rows
    brick_u = (u * columns + 0.5 * (row % 2)) % 1.0
    brick_v = (v * rows) % 1.0
    column = np.floor((u * columns + 0.5 * (row % 2)) % columns).astype(np.int64) % columns
    shade = _hash01(column, row, seed)
    mortar = np.maximum(
        np.clip((0.065 - np.minimum(brick_u, 1.0 - brick_u)) / 0.065, 0.0, 1.0),
        np.clip((0.075 - np.minimum(brick_v, 1.0 - brick_v)) / 0.075, 0.0, 1.0),
    )
    return shade, mortar


def _surface(spec: MaterialSpec, variant: dict, size: int) -> np.ndarray:
    u, v = np.meshgrid(_axis(size), _axis(size))
    seed = material_seed(spec)
    wear = variant["wear"]
    rgb = _solid(spec.color, u.shape)
    detail = _noise(u, v, (32, 32), seed + 1) - 0.5
    broad = _noise(u, v, (6, 6), seed + 2)

    if spec.kind == "clapboard":
        rows = 8
        row = np.floor(v * rows).astype(np.int64) % rows
        fv = (v * rows) % 1.0
        shade = _hash01(np.zeros_like(row), row, seed + 3) - 0.5
        grain = _noise(u, v, (48, 6), seed + 4) - 0.5
        rgb *= (0.91 + 0.17 * broad + 0.18 * shade + 0.16 * grain)[..., None]
        groove = np.clip((0.075 - np.minimum(fv, 1.0 - fv)) / 0.075, 0.0, 1.0)
        rgb = _blend(rgb, (65, 65, 52), groove * 0.65)
        peel = np.clip((broad - (0.88 - wear * 0.34)) * 9.0, 0.0, 1.0)
        rgb = _blend(rgb, (102, 77, 49), peel)
    elif spec.kind in {"plywood", "hotel_wood", "dock_timber"}:
        rows = 4 if spec.kind != "plywood" else 2
        row = np.floor(v * rows).astype(np.int64) % rows
        fv = (v * rows) % 1.0
        shade = _hash01(np.zeros_like(row), row, seed + 5) - 0.5
        grain = _noise(u, v, (56, 5), seed + 6)
        line = 0.5 + 0.5 * np.sin(math.tau * (u * 13.0 + grain * 0.65))
        rgb *= (0.80 + 0.24 * grain + 0.16 * shade + 0.08 * line)[..., None]
        seam = np.clip((0.025 - np.minimum(fv, 1.0 - fv)) / 0.025, 0.0, 1.0)
        rgb = _blend(rgb, (48, 39, 29), seam * 0.65)
        if spec.kind == "plywood":
            fu = (u * 2.0) % 1.0
            join = np.clip((0.015 - np.minimum(fu, 1.0 - fu)) / 0.015, 0.0, 1.0)
            rgb = _blend(rgb, (74, 57, 37), join * 0.5)
        if spec.kind == "dock_timber":
            salt = np.clip((_noise(u, v, (11, 11), seed + 7) - (0.89 - wear * 0.25)) * 6.0, 0.0, 1.0)
            rgb = _blend(rgb, (159, 157, 133), salt * 0.65)
            rgb *= (0.83 + 0.15 * _noise(u, v, (3, 18), seed + 8))[..., None]
    elif spec.kind == "corrugated":
        ridge = 0.5 + 0.5 * np.cos(math.tau * u * 16.0)
        streak = _noise(u, v, (9, 30), seed + 9)
        rgb *= (0.72 + 0.36 * ridge + 0.12 * streak)[..., None]
        rust = np.clip((0.58 * broad + 0.42 * streak - (0.79 - wear * 0.37)) * 6.5, 0.0, 1.0)
        rgb = _blend(rgb, (139, 65, 34), rust)
        dark_rust = np.clip((rust - 0.72) * 2.5, 0.0, 1.0)
        rgb = _blend(rgb, (75, 44, 32), dark_rust * 0.6)
    elif spec.kind == "fieldstone":
        edge, cell = _voronoi(u, v, 6, seed + 10)
        rgb *= (0.72 + 0.48 * cell + 0.14 * detail)[..., None]
        rgb = _blend(rgb, (65, 65, 57), np.clip((0.075 - edge) / 0.075, 0.0, 1.0))
        lichen = np.clip((broad - (0.87 - wear * 0.22)) * 7.0, 0.0, 1.0)
        rgb = _blend(rgb, (91, 105, 70), lichen * 0.55)
    elif spec.kind in {"stucco", "asphalt", "bridge_concrete", "precast"}:
        if spec.kind == "asphalt":
            aggregate = _noise(u, v, (128, 128), seed + 11)
            rgb *= (0.75 + 0.43 * aggregate + 0.12 * broad)[..., None]
            rgb = _blend(rgb, (157, 148, 127), np.clip((aggregate - 0.88) * 5.0, 0.0, 0.45))
        else:
            pores = _noise(u, v, (96, 96), seed + 12)
            rgb *= (0.90 + 0.16 * broad + 0.10 * detail)[..., None]
            rgb = _blend(rgb, (70, 73, 69), np.clip((pores - 0.965) * 15.0, 0.0, 0.55))
        if spec.kind in {"stucco", "asphalt", "bridge_concrete"}:
            edge, _ = _voronoi(u, v, 7 if spec.kind == "stucco" else 5, seed + 13)
            gate = np.clip((_noise(u, v, (3, 3), seed + 14) - 0.38) * 4.0, 0.0, 1.0)
            crack = np.clip(((0.010 + wear * 0.018) - edge) / (0.010 + wear * 0.018), 0.0, 1.0)
            rgb = _blend(rgb, (54, 52, 45), crack * gate * (0.35 + wear * 0.45))
        if spec.kind == "bridge_concrete":
            streak = _noise(u, v, (12, 3), seed + 15)
            rgb *= (0.88 + 0.16 * streak)[..., None]
    elif spec.kind == "enamel":
        rgb *= (0.96 + 0.07 * broad)[..., None]
        chips = _noise(u, v, (38, 38), seed + 16)
        chip_mask = np.clip((chips - (0.975 - wear * 0.12)) * 22.0, 0.0, 1.0)
        rgb = _blend(rgb, (64, 72, 69), chip_mask)
        scratch = np.clip((0.012 - np.abs(((u * 17.0 + v * 6.0) % 1.0) - 0.5)) / 0.012, 0.0, 1.0)
        rgb = _blend(rgb, (192, 198, 181), scratch * wear * 0.12)
    elif spec.kind == "brick":
        shade, mortar = _brick_fields(u, v, 4, 8, seed + 17)
        rgb *= (0.72 + 0.48 * shade + 0.10 * detail)[..., None]
        rgb = _blend(rgb, (123, 116, 103), mortar * 0.85)
    elif spec.kind in {"brushed", "bleacher"}:
        brush = _noise(u, v, (5, 160), seed + 18)
        line = 0.5 + 0.5 * np.sin(math.tau * v * 128.0)
        rgb *= (0.82 + 0.24 * brush + 0.07 * line + 0.08 * broad)[..., None]
        if spec.kind == "bleacher":
            tread = 0.5 + 0.5 * np.cos(math.tau * v * 16.0)
            rgb *= (0.86 + 0.19 * tread)[..., None]
            scuff = np.clip((_noise(u, v, (24, 8), seed + 19) - 0.76) * 3.0, 0.0, 1.0)
            rgb = _blend(rgb, (89, 94, 91), scuff * wear * 0.35)
    elif spec.kind == "glazing":
        cloud = _noise(u, v, (5, 5), seed + 20)
        reflection = 0.5 + 0.5 * np.sin(math.tau * (u + v) * 2.0)
        rgb *= (0.73 + 0.35 * cloud + 0.12 * reflection)[..., None]
        rgb = _blend(rgb, (136, 190, 190), np.clip((reflection - 0.80) * 1.8, 0.0, 0.25))
    elif spec.kind == "lobby_tile":
        fu = (u * 2.0) % 1.0
        fv = (v * 2.0) % 1.0
        vein_noise = _noise(u, v, (9, 9), seed + 21)
        vein = 0.5 + 0.5 * np.sin(math.tau * (u * 3.0 + v * 2.0 + vein_noise))
        rgb *= (0.83 + 0.22 * vein + 0.10 * broad)[..., None]
        grout = np.maximum(
            np.clip((0.018 - np.minimum(fu, 1.0 - fu)) / 0.018, 0.0, 1.0),
            np.clip((0.018 - np.minimum(fv, 1.0 - fv)) / 0.018, 0.0, 1.0),
        )
        rgb = _blend(rgb, (72, 75, 72), grout * 0.7)
    elif spec.kind == "hotel_accent":
        phase = (v * 3.0) % 3.0
        band = np.floor(v * 3.0).astype(np.int64) % 3
        colors = np.asarray([(43, 107, 111), (202, 184, 142), (166, 91, 55)], dtype=np.float64) / 255.0
        rgb = colors[band]
        rgb *= (0.93 + 0.10 * broad + 0.05 * detail)[..., None]
        edge = np.minimum(phase % 1.0, 1.0 - (phase % 1.0))
        rgb *= (0.96 + 0.04 * np.clip(edge / 0.04, 0.0, 1.0))[..., None]
    elif spec.kind == "ice_blocks":
        shade, mortar = _brick_fields(u, v, 3, 4, seed + 22)
        cloud = _noise(u, v, (10, 10), seed + 23)
        rgb *= (0.75 + 0.30 * cloud + 0.15 * shade)[..., None]
        rgb = _blend(rgb, (216, 235, 234), mortar * 0.88)
        frost = np.clip((cloud - 0.76) * 2.5, 0.0, 0.35)
        rgb = _blend(rgb, (230, 240, 237), frost)
    elif spec.kind == "snow":
        fine = _noise(u, v, (96, 96), seed + 24)
        rgb *= (0.91 + 0.10 * broad + 0.055 * fine)[..., None]
        sparkle = np.clip((fine - 0.978) * 25.0, 0.0, 0.75)
        rgb = _blend(rgb, (255, 255, 247), sparkle)
        dirty = np.clip((broad - (0.94 - wear * 0.20)) * 4.0, 0.0, 0.45)
        rgb = _blend(rgb, (157, 164, 157), dirty * wear)
    elif spec.kind == "galvanized":
        edge, cell = _voronoi(u, v, 28, seed + 25)
        rgb *= (0.69 + 0.53 * cell + 0.09 * detail)[..., None]
        rgb = _blend(rgb, (195, 203, 199), np.clip((0.028 - edge) / 0.028, 0.0, 0.25))
    elif spec.kind == "court_paint":
        grain = _noise(u, v, (110, 110), seed + 26)
        rgb *= (0.84 + 0.25 * grain + 0.09 * broad)[..., None]
        paint_loss = np.clip((broad - (0.94 - wear * 0.29)) * 6.0, 0.0, 0.8)
        rgb = _blend(rgb, (157, 157, 137), paint_loss)
    else:
        raise ValueError(f"Unknown material recipe: {spec.kind}")

    gray = np.mean(rgb, axis=2, keepdims=True)
    rgb = gray + (rgb - gray) * variant["saturation"]
    gain = np.asarray(variant["gain"], dtype=np.float64) * variant["brightness"]
    rgb *= gain
    return np.clip(rgb, 0.0, 1.0)


def render_procedural_tile(spec: MaterialSpec, variant: dict, size: int = SIZE) -> Image.Image:
    if size < 16:
        raise ValueError("size must be at least 16 pixels")
    pixels = (_surface(spec, variant, size) * 255.0 + 0.5).astype(np.uint8)
    return Image.fromarray(pixels, "RGB")


def source_path(spec: MaterialSpec, variant: dict) -> Path:
    return SOURCE_ROOT / spec.pack / "sources" / f"{spec.name}__{variant['id']}.png"


def receipt_path(spec: MaterialSpec, variant: dict) -> Path:
    return SOURCE_ROOT / spec.pack / "receipts" / f"{spec.name}__{variant['id']}.json"


def tile_path(spec: MaterialSpec, variant: dict) -> Path:
    return TILE_ROOT / spec.pack / f"{spec.name}__{variant['id']}.png"


def validate_tile(path: Path, expected_size: int = SIZE) -> dict:
    with Image.open(path) as image:
        if image.size != (expected_size, expected_size):
            raise ValueError(f"{path}: expected {expected_size} x {expected_size}, got {image.size}")
        if image.mode != "RGB":
            raise ValueError(f"{path}: expected RGB, got {image.mode}")
        pixels = np.asarray(image)
    horizontal = np.abs(pixels[0, :, :].astype(np.int16) - pixels[-1, :, :].astype(np.int16))
    vertical = np.abs(pixels[:, 0, :].astype(np.int16) - pixels[:, -1, :].astype(np.int16))
    edge_max = int(max(horizontal.max(), vertical.max()))
    if edge_max:
        raise ValueError(f"{path}: opposite edges differ by up to {edge_max} channel values")
    deltas_x = np.abs(np.diff(pixels.astype(np.int16), axis=1))
    deltas_y = np.abs(np.diff(pixels.astype(np.int16), axis=0))
    return {
        "path": relative(path),
        "size": expected_size,
        "mode": "RGB",
        "sampler": "nearest",
        "wrap": "REPEAT",
        "texel_density_px_per_m": TEXEL_DENSITY,
        "uv_metres_per_repeat": 1.0,
        "opposite_edge_max": edge_max,
        "wrap_step_mean": float((horizontal.mean() + vertical.mean()) / 2.0),
        "interior_step_mean": float((deltas_x.mean() + deltas_y.mean()) / 2.0),
        "status": "PASS",
    }


def _save_png(image: Image.Image, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, "PNG", optimize=True)


def generate_textures(status: dict) -> dict[str, list[dict]]:
    all_records: dict[str, list[dict]] = {}
    for pack, title in PACKS.items():
        records = []
        for spec in materials_for_pack(pack):
            for variant in VARIANTS:
                image = render_procedural_tile(spec, variant)
                source = source_path(spec, variant)
                tile = tile_path(spec, variant)
                receipt = receipt_path(spec, variant)
                _save_png(image, source)
                _save_png(image, tile)
                source_record = {
                    "schema": 1,
                    "work_order": "WO-C12-012",
                    "pack": pack,
                    "material": spec.name,
                    "recipe": spec.kind,
                    "variant": variant["id"],
                    "wear": variant["wear"],
                    "generation_method": "procedural",
                    "generator": "tools/urban_skins_generate.py",
                    "lora_generation": False,
                    "lora": None,
                    "prompt": None,
                    "lora_status": status,
                    "seed": material_seed(spec),
                    "output": relative(source),
                    "sha256": sha256_file(source),
                    "size": SIZE,
                    "texel_density": "512 px per metre",
                    "sampler": "nearest",
                    "wrap": "REPEAT",
                    "uv_metres_per_repeat": 1.0,
                    "surface_only": True,
                    "baked_features": [],
                }
                write_json(receipt, source_record)
                record = {
                    "output": tile.name,
                    "path": relative(tile),
                    "pack": pack,
                    "material": spec.name,
                    "recipe": spec.kind,
                    "variant": variant["id"],
                    "wear": variant["wear"],
                    "generation_method": "procedural",
                    "generator": "tools/urban_skins_generate.py",
                    "lora_generation": False,
                    "lora": None,
                    "prompt": None,
                    "seed": material_seed(spec),
                    "source": relative(source),
                    "source_sha256": sha256_file(source),
                    "source_receipt": relative(receipt),
                    "source_receipt_sha256": sha256_file(receipt),
                    "sha256": sha256_file(tile),
                    "size": SIZE,
                    "texel_density": "512 px per metre",
                    "texel_density_px_per_m": TEXEL_DENSITY,
                    "uv_metres_per_repeat": 1.0,
                    "sampler": "nearest",
                    "wrap": "REPEAT",
                    "aesthetic": "Kolmogorov-inspired procedural",
                    "seam_method": "periodic-procedural-matching-endpoints",
                    "surface_only": True,
                    "baked_features": [],
                    "geometry_authored_features": ["doors", "windows", "mullions", "railings", "stairs", "openings"],
                }
                records.append(record)
        manifest = {
            "schema": 1,
            "work_order": "WO-C12-012",
            "pack": pack,
            "title": title,
            "generation_method": "procedural",
            "lora_generation": False,
            "lora_status": status,
            "size": SIZE,
            "texel_density": "512 px per metre",
            "texel_density_px_per_m": TEXEL_DENSITY,
            "uv_metres_per_repeat": 1.0,
            "sampler": "nearest",
            "wrap": "REPEAT",
            "textures": records,
        }
        write_json(TILE_ROOT / pack / "manifest.json", manifest)
        all_records[pack] = records
    root_manifest = {
        "schema": 1,
        "work_order": "WO-C12-012",
        "generation_method": "procedural",
        "lora_generation": False,
        "texture_count": sum(len(items) for items in all_records.values()),
        "packs": [
            {"pack": pack, "manifest": relative(TILE_ROOT / pack / "manifest.json"), "texture_count": len(records)}
            for pack, records in all_records.items()
        ],
    }
    write_json(TILE_ROOT / "manifest.json", root_manifest)
    return all_records


def _font(size: int) -> ImageFont.ImageFont:
    return ImageFont.load_default(size=size)


def generate_visual_receipts() -> dict:
    swatches = []
    seam_renders = []
    pack_sheets = []
    for pack, title in PACKS.items():
        specs = materials_for_pack(pack)
        sheet = Image.new("RGB", (680, 52 + len(specs) * 172), (28, 31, 32))
        draw = ImageDraw.Draw(sheet)
        draw.text((14, 14), f"{title} - procedural, 512 px/m", fill=(238, 238, 224), font=_font(18))
        for row, spec in enumerate(specs):
            y = 52 + row * 172
            draw.text((12, y + 52), spec.name.replace("_", "\n"), fill=(228, 228, 215), font=_font(15))
            for column, variant in enumerate(VARIANTS):
                swatch = render_procedural_tile(spec, variant).resize((144, 144), Image.Resampling.NEAREST)
                x = 194 + column * 160
                sheet.paste(swatch, (x, y + 4))
                draw.text((x + 20, y + 151), variant["id"], fill=(219, 219, 207), font=_font(13))
        swatch_path = DELIVERY_ROOT / "swatches" / f"{pack}.png"
        _save_png(sheet, swatch_path)
        swatches.append(relative(swatch_path))
        pack_sheets.append(sheet)

        for spec in specs:
            variant = VARIANTS[1]
            tile = render_procedural_tile(spec, variant).resize((128, 128), Image.Resampling.NEAREST)
            repeated = Image.new("RGB", (384, 384))
            for y in range(3):
                for x in range(3):
                    repeated.paste(tile, (x * 128, y * 128))
            seam_path = DELIVERY_ROOT / "seams" / pack / f"{spec.name}.png"
            _save_png(repeated, seam_path)
            seam_renders.append(relative(seam_path))

    gap = 12
    combined = Image.new("RGB", (680, sum(item.height for item in pack_sheets) + gap * 2), (28, 31, 32))
    y = 0
    for sheet in pack_sheets:
        combined.paste(sheet, (0, y))
        y += sheet.height + gap
    combined_path = DELIVERY_ROOT / "swatch-contact-sheet.png"
    _save_png(combined, combined_path)
    return {
        "swatch_contact_sheet": relative(combined_path),
        "pack_swatches": swatches,
        "seam_renders": seam_renders,
        "seam_repeat": "3 x 3 repeats of the weathered variant; nearest sampling; 1 m per source tile",
    }


def inspect_glb_positions(path: Path) -> dict:
    data = path.read_bytes()
    if len(data) < 20 or data[:4] != b"glTF":
        raise ValueError(f"Not a GLB: {path}")
    offset = 12
    document = None
    binary = None
    while offset + 8 <= len(data):
        length, kind = struct.unpack_from("<II", data, offset)
        offset += 8
        chunk = data[offset:offset + length]
        offset += length
        if kind == 0x4E4F534A:
            document = json.loads(chunk.decode("utf-8").rstrip(" \t\r\n\0"))
        elif kind == 0x004E4942:
            binary = chunk
    if document is None or binary is None:
        raise ValueError(f"GLB lacks JSON or BIN chunk: {path}")

    accessors = []
    digest = hashlib.sha256()
    global_min = [math.inf, math.inf, math.inf]
    global_max = [-math.inf, -math.inf, -math.inf]
    for mesh_index, mesh in enumerate(document.get("meshes", [])):
        for primitive_index, primitive in enumerate(mesh.get("primitives", [])):
            accessor_index = primitive.get("attributes", {}).get("POSITION")
            if accessor_index is None:
                continue
            accessor = document["accessors"][accessor_index]
            if accessor.get("componentType") != 5126 or accessor.get("type") != "VEC3":
                raise ValueError(f"Unsupported POSITION accessor in {path}: {accessor_index}")
            view = document["bufferViews"][accessor["bufferView"]]
            start = view.get("byteOffset", 0) + accessor.get("byteOffset", 0)
            stride = view.get("byteStride", 12)
            count = accessor["count"]
            if stride == 12:
                position_bytes = binary[start:start + count * 12]
            else:
                position_bytes = b"".join(binary[start + i * stride:start + i * stride + 12] for i in range(count))
            if len(position_bytes) != count * 12:
                raise ValueError(f"Truncated POSITION accessor in {path}: {accessor_index}")
            values = struct.iter_unpack("<fff", position_bytes)
            for point in values:
                for axis in range(3):
                    global_min[axis] = min(global_min[axis], point[axis])
                    global_max[axis] = max(global_max[axis], point[axis])
            accessor_hash = hashlib.sha256(position_bytes).hexdigest()
            digest.update(f"{mesh_index}:{primitive_index}:{accessor_index}\0".encode())
            digest.update(position_bytes)
            accessors.append({
                "mesh": mesh_index,
                "primitive": primitive_index,
                "accessor": accessor_index,
                "count": count,
                "byte_length": len(position_bytes),
                "sha256": accessor_hash,
                "min": accessor.get("min"),
                "max": accessor.get("max"),
            })
    if not accessors:
        raise ValueError(f"No POSITION accessors in {path}")
    return {
        "position_sha256": digest.hexdigest(),
        "position_accessors": accessors,
        "bounds_gltf": {"min": global_min, "max": global_max},
    }


def generate_bindings() -> tuple[dict, dict]:
    manifest = json.loads((ROOT / "out_sand3d" / "manifest.json").read_text())
    pieces = {item["file"]: item for item in manifest["pieces"]}
    rows = []
    family_gates = []
    for family, family_spec in FAMILIES.items():
        source = ROOT / "out_sand3d" / family_spec["source"]
        before_hash = sha256_file(source)
        inspected = inspect_glb_positions(source)
        piece = pieces[family_spec["source"]]
        family_rows = []
        for variant in VARIANTS:
            assignments = {}
            for role, material_name in family_spec["assignments"].items():
                spec = MATERIAL_BY_NAME[material_name]
                tile = tile_path(spec, variant)
                assignments[role] = {
                    "material": material_name,
                    "tile": relative(tile),
                    "tile_sha256": sha256_file(tile),
                    "sampler": "nearest",
                    "wrap": "REPEAT",
                    "texel_density_px_per_m": TEXEL_DENSITY,
                    "uv_metres_per_repeat": 1.0,
                }
            binding_path = DELIVERY_ROOT / "bindings" / family / f"{variant['id']}.json"
            binding = {
                "schema": 1,
                "work_order": "WO-C12-012",
                "id": f"urban-skin.{family}.{variant['id']}",
                "family": family,
                "variant": variant["id"],
                "generation_method": "procedural",
                "lora_generation": False,
                "material_only": True,
                "source_glb": relative(source),
                "source_glb_sha256": before_hash,
                "position_sha256": inspected["position_sha256"],
                "position_accessors": inspected["position_accessors"],
                "bounds_gltf": inspected["bounds_gltf"],
                "target_mm": piece["target_mm"],
                "world_dims_mm": piece["world_dims_mm"],
                "socket_type": piece.get("socketType", "unspecified"),
                "collider_mode": piece.get("colliderMode", "unspecified"),
                "semantic_assignments": assignments,
                "geometry_policy": "bindings only; no geometry export or source mutation",
                "surface_only": True,
                "baked_features": [],
            }
            write_json(binding_path, binding)
            row = {
                "binding_id": binding["id"],
                "binding": relative(binding_path),
                "family": family,
                "variant": variant["id"],
                "source_glb": relative(source),
                "source_glb_sha256": before_hash,
                "position_sha256": inspected["position_sha256"],
                "bounds_gltf": inspected["bounds_gltf"],
                "target_mm": piece["target_mm"],
                "world_dims_mm": piece["world_dims_mm"],
                "socket_type": binding["socket_type"],
                "collider_mode": binding["collider_mode"],
                "material_only": True,
                "assignment_count": len(assignments),
                "status": "PASS",
            }
            rows.append(row)
            family_rows.append(row)
        after_hash = sha256_file(source)
        identical = (
            before_hash == after_hash
            and len({row["position_sha256"] for row in family_rows}) == 1
            and len({json.dumps(row["bounds_gltf"], sort_keys=True) for row in family_rows}) == 1
            and len({row["socket_type"] for row in family_rows}) == 1
        )
        family_gates.append({
            "family": family,
            "source_glb": relative(source),
            "source_before_sha256": before_hash,
            "source_after_sha256": after_hash,
            "position_sha256": inspected["position_sha256"],
            "bounds_gltf": inspected["bounds_gltf"],
            "socket_type": piece.get("socketType", "unspecified"),
            "variant_count": len(family_rows),
            "status": "PASS" if identical else "FAIL",
        })
    matrix = {
        "schema": 1,
        "work_order": "WO-C12-012",
        "contract": "Material bindings reference unchanged geometry. Swaps retain source file, POSITION bytes, bounds, and socket type.",
        "row_count": len(rows),
        "rows": rows,
    }
    write_json(DELIVERY_ROOT / "compatibility-matrix.json", matrix)
    csv_path = DELIVERY_ROOT / "compatibility-matrix.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)
    buffer = io.StringIO()
    fields = [
        "binding_id", "family", "variant", "source_glb", "source_glb_sha256", "position_sha256",
        "bounds_gltf", "world_dims_mm", "socket_type", "collider_mode", "assignment_count", "status",
    ]
    writer = csv.DictWriter(buffer, fieldnames=fields, extrasaction="ignore")
    writer.writeheader()
    for row in rows:
        flattened = dict(row)
        flattened["bounds_gltf"] = json.dumps(row["bounds_gltf"], separators=(",", ":"))
        flattened["world_dims_mm"] = json.dumps(row["world_dims_mm"], separators=(",", ":"))
        writer.writerow(flattened)
    csv_path.write_text(buffer.getvalue())
    gate = {
        "schema": 1,
        "work_order": "WO-C12-012",
        "status": "PASS" if all(item["status"] == "PASS" for item in family_gates) else "FAIL",
        "method": "Read source GLBs before and after writing JSON-only material bindings; compare SHA-256, POSITION accessor bytes, computed bounds, and socket metadata.",
        "binding_count": len(rows),
        "generated_glb_count": 0,
        "existing_glbs_modified": any(item["source_before_sha256"] != item["source_after_sha256"] for item in family_gates),
        "families": family_gates,
    }
    write_json(DELIVERY_ROOT / "material-only-gate.json", gate)
    if gate["status"] != "PASS":
        raise RuntimeError("Material-only geometry gate failed")
    return matrix, gate


def validate_generated_outputs() -> dict:
    checks = []
    for pack in PACKS:
        manifest = json.loads((TILE_ROOT / pack / "manifest.json").read_text())
        for record in manifest["textures"]:
            checks.append(validate_tile(ROOT / record["path"]))
    report = {
        "schema": 1,
        "work_order": "WO-C12-012",
        "status": "PASS",
        "texture_count": len(checks),
        "required_size": [SIZE, SIZE],
        "texel_density_px_per_m": TEXEL_DENSITY,
        "sampler": "nearest",
        "wrap": "REPEAT",
        "maximum_opposite_edge_channel_delta": max(item["opposite_edge_max"] for item in checks),
        "checks": checks,
        "note": "Exact opposite-edge equality and 3 x 3 nearest-sampled seam renders support the material gate; no geometry scene or 40 m camera claim is made.",
    }
    write_json(DELIVERY_ROOT / "validation.json", report)
    return report


def generate() -> dict:
    status = lora_status()
    records = generate_textures(status)
    visuals = generate_visual_receipts()
    matrix, gate = generate_bindings()
    validation = validate_generated_outputs()
    delivery = {
        "schema": 1,
        "work_order": "WO-C12-012",
        "generation_method": "procedural",
        "lora_generation": False,
        "lora_status": status,
        "texture_count": sum(len(items) for items in records.values()),
        "binding_count": matrix["row_count"],
        "texel_density": "512 px per metre",
        "texel_density_px_per_m": TEXEL_DENSITY,
        "uv_metres_per_repeat": 1.0,
        "sampler": "nearest",
        "wrap": "REPEAT",
        "surface_only": True,
        "baked_features": [],
        "packs": [
            {
                "pack": pack,
                "manifest": relative(TILE_ROOT / pack / "manifest.json"),
                "texture_count": len(items),
            }
            for pack, items in records.items()
        ],
        "compatibility_matrix": relative(DELIVERY_ROOT / "compatibility-matrix.json"),
        "compatibility_matrix_csv": relative(DELIVERY_ROOT / "compatibility-matrix.csv"),
        "material_only_gate": relative(DELIVERY_ROOT / "material-only-gate.json"),
        "material_only_status": gate["status"],
        "validation": {
            "status": validation["status"],
            "report": relative(DELIVERY_ROOT / "validation.json"),
            "maximum_opposite_edge_channel_delta": validation["maximum_opposite_edge_channel_delta"],
        },
        **visuals,
    }
    write_json(DELIVERY_ROOT / "manifest.json", delivery)
    return delivery


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate existing tiles without regenerating them.")
    args = parser.parse_args()
    if args.check:
        report = validate_generated_outputs()
        print(json.dumps({"status": report["status"], "texture_count": report["texture_count"]}, indent=2))
        return 0
    delivery = generate()
    print(json.dumps({
        "status": delivery["validation"]["status"],
        "generation_method": delivery["generation_method"],
        "lora_generation": delivery["lora_generation"],
        "texture_count": delivery["texture_count"],
        "binding_count": delivery["binding_count"],
        "delivery": relative(DELIVERY_ROOT / "manifest.json"),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
