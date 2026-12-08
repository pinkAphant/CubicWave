"""Foil-backed eight-tablet medicine blister card, 96 x 62 x 14 mm."""
import sand3d as s3d

WIDTH = 96
DEPTH = 62
HEIGHT = 14
FOIL_T = 8
DOME_H = 6

FOIL = ("brushed_steel", "#CFD5DC")
BUBBLE = ("plastic", "#E8F4FA")


def build():
    card = s3d.at(s3d.material(s3d.box("foil_backing_sheet", WIDTH, DEPTH, FOIL_T), *FOIL), z=0)
    parts = [card]
    with s3d.facets(6):
        for row, y in enumerate((-15, 15)):
            for col, x in enumerate((-36, -12, 12, 36)):
                bubble = s3d.at(
                    s3d.material(s3d.cone(f"tablet_pane_bubble_{row * 4 + col + 1}", 20, DOME_H, d2=10), *BUBBLE),
                    x=x,
                    y=y,
                    z=FOIL_T,
                )
                parts.append(bubble)
    return s3d.assembly("pill_blister_pack_card", *parts)
