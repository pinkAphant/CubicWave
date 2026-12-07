"""Heavily rusted riveted steel desert water tower with mismatched weld-patch plates (2100x2100x4400 mm)."""
import sand3d as s3d

RUST_A = ("steel", "#6E3C22")
RUST_B = ("steel", "#8C5230")
PATCH = ("painted_metal", "#586670")


def build():
    parts = []
    for sx in (-620, 620):
        for sy in (-620, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 120, 120, 2250), *RUST_A), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ring_deck", 1900, 1900, 90), *RUST_A), z=2250))
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_hull", 1680, 1480), *RUST_B), z=2340))
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cone", 1850, 580, d2=90), *RUST_A), z=3820))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe", 180, 2340), *RUST_A), z=0))
    # Welded patch plates bolted to tank hull
    parts.append(s3d.at(s3d.material(s3d.box("patch_1", 460, 40, 380), *PATCH), x=-120, y=-835, z=2780))
    parts.append(s3d.at(s3d.material(s3d.box("patch_2", 360, 40, 290), *PATCH), x=280, y=-815, z=3280, rz=-22))
    asm = s3d.assembly("water_tower_riveted_patched", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
