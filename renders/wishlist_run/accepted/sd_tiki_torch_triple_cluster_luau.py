"""Triple-stem luau bamboo torch cluster in a stone planter (480x480x1650 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7D80")
ROCK = ("rock", "#A8A6A0")
PINE = ("pine", "#C8A258")
BRASS = ("brass", "#C99A3B")
FLAME = ("light", "#FF9424")


def build():
    parts = []
    with s3d.facets(12):
        planter = s3d.at(s3d.material(s3d.cylinder("stone_planter", 480, 220), *CONCRETE), z=0)
        parts.append(planter)
        for i, (px, py) in enumerate([(-110, 0), (110, 0), (0, 110)]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pebble_{i}", 110), *ROCK), x=px, y=py, z=200))

    # Three diverging bamboo torches
    for i, (tx, ty, rx, ry) in enumerate([(-120, 0, 0, -14), (120, 0, 0, 14), (0, 120, 14, 0)]):
        with s3d.facets(8):
            stalk = s3d.at(s3d.material(s3d.cylinder(f"bamboo_stalk_{i}", 48, 1180), *PINE), x=tx, y=ty, z=220, rx=rx, ry=ry)
            can = s3d.at(s3d.material(s3d.cylinder(f"brass_canister_{i}", 96, 110), *BRASS), x=tx, y=ty, z=1380, rx=rx, ry=ry)
            flame = s3d.at(s3d.material(s3d.cone(f"torch_flame_{i}", 84, 160, d2=12), *FLAME), x=tx, y=ty, z=1490, rx=rx, ry=ry)
            parts.extend([stalk, can, flame])

    return s3d.assembly("sd_tiki_torch_triple_cluster_luau", *parts)
