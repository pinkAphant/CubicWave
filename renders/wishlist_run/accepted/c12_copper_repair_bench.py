"""Rust C12 copper skin repair bench seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) heavy repair bench with anvil horn, tool rack, and clamped vise. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#b87333")
OXIDE = ("painted_metal", "#3a8e7e")
STEEL = ("steel", "#484e54")
BIRCH = ("birch", "#d8b982")


def build():
    parts = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{sx}_{sy}", 70, 70, 820), *STEEL), x=sx * 620, y=sy * 320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1240, 640, 40), *OXIDE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bench_top", 1400, 700, 60), *BIRCH), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("back_splash", 1400, 40, 420), *OXIDE), y=330, z=880))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("anvil_base", 220, 120), *STEEL), x=-380, y=-40, z=880))
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 160, 260, d2=20), *STEEL), x=-220, y=-40, z=940, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 36, 180), *COPPER), x=520, y=-260, z=900, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 80, 140), *STEEL), x=520, y=-320, z=880))
    return s3d.assembly("c12_copper_repair_bench", *parts)
