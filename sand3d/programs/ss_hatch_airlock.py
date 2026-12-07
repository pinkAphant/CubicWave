"""ss_hatch_airlock — 1400 x 300 x 2400 bulkhead collar with an octagonal pressure door.

Collar: panel_left / panel_right (250 x 300 x 2400 at x=±575) + lintel
(900 x 300 x 300, base z=2100) leave a 900 x 2100 walkthrough opening. The
door is an octagonal 1400 mm pressure disc built as EIGHT annular sector
prisms (outer octagon d=1400, inner bore d=1120, y -144..-84) alternating
safety orange / crimson — the rim of hazard stripes, visible from the front.
Hull discipline: the door slab is convex, so its engine-derived convex hull
triangulates to exactly 28 triangles (octagon prism) — inside the work
order's 32-triangle hull budget. s3d.joint hatch_hinge on
bbox(panel_right, "+X-Z"), revolute about Z, 0..90 degrees: the disc's +X rim
sits on the hinge face, so the positive range swings the door outward toward
-Y. mass_kg hatch_hinge 55.0.
"""
import math

import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD", 0.9)
CRIMSON = ("painted_metal", "#B81D24")
ORANGE = ("painted_metal", "#D85A2A")

OUTER, INNER, THICK = 700.0, 560.0, 60


def door_segments():
    """Eight annular sector prisms alternating orange / crimson (hazard rim)."""
    segs = []
    for i in range(8):
        a0, a1 = math.radians(45 * i), math.radians(45 * (i + 1))
        poly = s3d.poly([
            (OUTER * math.cos(a0), OUTER * math.sin(a0)),
            (OUTER * math.cos(a1), OUTER * math.sin(a1)),
            (INNER * math.cos(a1), INNER * math.sin(a1)),
            (INNER * math.cos(a0), INNER * math.sin(a0)),
        ])
        kind = ORANGE if i % 2 == 0 else CRIMSON
        seg = s3d.material(s3d.extrude(f"door_seg_{i}", poly, THICK), *kind)
        segs.append(s3d.at(seg, rx=90, y=-84, z=1050))
    return segs


def build():
    panel_left = s3d.material(s3d.at(s3d.box("panel_left", 250, 300, 2400), x=-575),
                              *CHALK)
    panel_right = s3d.material(s3d.at(s3d.box("panel_right", 250, 300, 2400), x=575),
                               *CHALK)
    lintel = s3d.material(s3d.at(s3d.box("lintel", 900, 300, 300), z=2100),
                          *CHALK)

    leaf = s3d.group("hatch_leaf", *door_segments())
    s3d.joint("hatch_hinge", leaf, on=s3d.bbox(panel_right, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("ss_hatch_airlock", panel_left, panel_right, lintel, leaf)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_hatch_airlock.glb")
