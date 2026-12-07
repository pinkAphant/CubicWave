"""ss_floor_tile — C12 station floor tile: 3000 x 3000 x 200 chalk deck slab.

Slate plinth slab (z 0..60) under a chalk deck slab (z 60..192) whose top is
chamfered 8 mm down to a 192 field; four 120 x 120 x 8 orange corner tabs sit
on that field flush with the 200 datum (z 192..200). No groove or pocket cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
ORANGE = ("painted_metal", "#D85A2A")


def build():
    base = s3d.material(s3d.box("floor_deck_base", 3000, 3000, 60), *SLATE)
    top = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("floor_deck_top", 3000, 3000, 132), 8, "top side"), z=60),
        *CHALK, roughness=0.9)

    tabs = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            tab = s3d.at(s3d.box("floor_tabs" if not tabs else "corner_tab", 120, 120, 8),
                         x=1390 * sx, y=1390 * sy, z=192)
            tabs.append(s3d.material(tab, *ORANGE))
    floor_tabs = s3d.join(*tabs)

    return s3d.assembly("ss_floor_tile", base, top, floor_tabs)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_floor_tile_3x3.glb")
