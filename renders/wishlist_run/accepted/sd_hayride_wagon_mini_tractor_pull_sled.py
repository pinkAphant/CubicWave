"""Compact kid-size hayride barrel cart with twin half-barrel seats."""
import sand3d as s3d

RUBBER = ("rubber", "#22252A")
RED = ("painted_metal", "#B83B28")
OAK = ("oak", "#754C2B")
PINE = ("pine", "#CFA754")

W, D, H = 920, 1450, 780


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            for sy in (-1, 1):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 180, 64), *RUBBER), x=sx * 390, y=sy * 560, z=90, ry=90))

    parts.append(s3d.at(s3d.material(s3d.box("chassis", 760, 1320, 60), *RED), z=180))
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 40, 1320, 40), *RED), x=sx * 440, z=620))
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{sx}_{sy}", 40, 40, 440), *RED), x=sx * 440, y=sy * 560, z=220))

    with s3d.facets(8):
        for sy in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"barrel_seat_{sy}", 420, 1240), *OAK), x=-620, y=sy * 320, z=420, ry=90))
            parts.append(s3d.at(s3d.material(s3d.box(f"straw_lining_{sy}", 1180, 320, 60), *PINE), y=sy * 320, z=620))

    return s3d.assembly("sd_hayride_wagon_mini_tractor_pull_sled", *parts)
