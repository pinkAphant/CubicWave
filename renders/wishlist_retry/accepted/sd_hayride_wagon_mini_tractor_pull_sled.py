"""Compact kid-size tractor-pulled barrel hayride sled seated at z=0 (920x1450x780mm)."""
import sand3d as s3d

RUBBER = ("rubber", "#22252A")
RED = ("painted_metal", "#B83B28")
OAK = ("oak", "#754C2B")
STRAW = ("pine", "#CFA754")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 180, 64), *RUBBER), x=sx * 390, y=sy * 520, z=90, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("chassis_deck", 780, 1280, 60), *RED), z=180))
    parts.append(s3d.at(s3d.material(s3d.box("drawbar_tongue", 60, 260, 50), *RED), y=-720, z=210))
    # Two half-cut barrel seats with straw lining
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"barrel_seat_{sy}", 680, 320, 320), *OAK), y=sy * 320, z=240))
        parts.append(s3d.at(s3d.material(s3d.box(f"straw_lining_{sy}", 620, 260, 60), *STRAW), y=sy * 320, z=560))
    return s3d.assembly("sd_hayride_wagon_mini_tractor_pull_sled", *parts)
