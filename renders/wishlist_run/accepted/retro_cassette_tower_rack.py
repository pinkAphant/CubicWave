"""Spinning wire-and-oak cassette tape tower with 40 stacked cases."""
import sand3d as s3d

OAK = ("oak", "#7A5836")
STEEL = ("steel", "#383C40")
CASE = ("plastic", "#D4CFC4")

WIDTH = 280
DEPTH = 260
HEIGHT = 1180


def build():
    parts = []
    # Square oak plinth and top cap
    plinth = s3d.at(s3d.material(s3d.box("oak_plinth", WIDTH, DEPTH, 40), *OAK), z=0)
    top_cap = s3d.at(s3d.material(s3d.box("oak_top_cap", WIDTH, DEPTH, 40), *OAK), z=HEIGHT - 40)
    parts.extend([plinth, top_cap])

    # Four vertical steel slotted wire-ladder columns
    with s3d.facets(6):
        for cx in (-120, 120):
            for cy in (-110, 110):
                col = s3d.at(s3d.material(s3d.cylinder(f"wire_col_{cx}_{cy}", 16, HEIGHT - 80), *STEEL), x=cx, y=cy, z=40)
                parts.append(col)

    # 40 stacked cassette cases (20 per side)
    with s3d.facets(8):
        for i in range(40):
            cz = 48 + i * 27
            case = s3d.at(s3d.material(s3d.box(f"cassette_case_{i}", 240, 220, 20), *CASE), z=cz)
            parts.append(case)

    return s3d.assembly("retro_cassette_tower_rack", *parts)
