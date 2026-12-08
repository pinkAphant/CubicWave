"""Hearthside wooden mitten and boot drying stand with 6 turned dowels."""
import sand3d as s3d

OAK = ("oak", "#8B5A2B")
BLUE = ("velvet", "#1D4ED8")
RED = ("velvet", "#C92A2A")

WIDTH = 420
DEPTH = 260
HEIGHT = 680


def build():
    parts = []
    # Slatted oak base seated at z=0
    for sy in (-100, 0, 100):
        slat = s3d.at(
            s3d.material(s3d.box(f"base_slat_{sy}", WIDTH, 40, 24), *OAK),
            y=sy,
            z=0,
        )
        parts.append(slat)

    # 6 angled turned oak dowels (3 pairs)
    with s3d.facets(8):
        for i, dx in enumerate((-140, 0, 140)):
            for j, sy in enumerate((-60, 60)):
                dowel = s3d.at(
                    s3d.material(s3d.cylinder(f"drying_dowel_{i}_{j}", 24, 620), *OAK),
                    x=dx,
                    y=sy,
                    z=24,
                    rx=12 if sy > 0 else -12,
                )
                parts.append(dowel)

    # Top crossbar connecting dowels at z=640..680
    crossbar = s3d.at(
        s3d.material(s3d.box("top_crossbar", WIDTH, 240, 40), *OAK),
        z=HEIGHT - 40,
    )
    parts.append(crossbar)

    # 2 blue mittens and 2 red wool socks draped over dowels
    for i, dx in enumerate((-140, 0, 140)):
        mat = BLUE if i != 1 else RED
        item = s3d.at(
            s3d.material(s3d.box(f"draped_item_{i}", 72, 24, 220), *mat),
            x=dx,
            y=-14,
            z=420,
            rx=-12,
        )
        parts.append(item)

    return s3d.assembly("xmas_mitten_drying_rack", *parts)
