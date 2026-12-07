"""Roadside motel twin horizontal cylindrical water tanks elevated on a steel trestle (2650x2200x3650 mm)."""
import sand3d as s3d

TANK_TAN = ("painted_metal", "#B8A586")
STEEL = ("steel", "#4A4E54")
RUST = ("steel", "#754328")


def build():
    parts = []
    # 6-post steel trestle
    for sx in (-950, 0, 950):
        for sy in (-780, 780):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 110, 110, 2350), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("deck", 2250, 1950, 90), *STEEL), z=2350))
    with s3d.facets(18):
        for ty in (-480, 480):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tank_{ty}", 860, 2150), *TANK_TAN), x=-1075, y=ty, z=2900, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_l_{ty}", 860, 80), *RUST), x=-1115, y=ty, z=2900, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_r_{ty}", 860, 80), *RUST), x=1075, y=ty, z=2900, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("downpipe", 140, 2440), *RUST), x=820, y=0, z=0))
    asm = s3d.assembly("water_tower_twin_motel", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
