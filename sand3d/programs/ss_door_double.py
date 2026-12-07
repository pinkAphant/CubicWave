"""ss_door_double — the Gala double door: two hinged leaves, teal glass slits.

Envelope: 3000 x 200 x 3000 (X in [-1500, +1500], Y in [-100, +100], Z in [0, 3000]).
Panels (900 wide) + lintel frame the 1200 x 2100 walkthrough. Two 600 x 42 x 2100
chalk leaves (y -92..-50) close it, each carrying a tall teal glass slit (proud to
the wall face, y -100..-92) and a brass pull near the meeting edge.
s3d.joint gala_hinge_l on bbox(panel_left, "+X-Z") and gala_hinge_r on
bbox(panel_right, "-X-Z"), revolute about Z, 0..90 degrees outward, masses
28 kg each (door_hinged_double precedent). Wall statics are implicit boxes;
the walkthrough core stays clear.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD", 0.9)
GLASS = ("glass", "#9FE8DC", 0.35)
BRASS = ("brass", "#C9A24A")


def _leaf(side):
    sgn = -1 if side == "l" else 1
    x0 = -300 if side == "l" else 300
    leaf = s3d.material(
        s3d.at(s3d.box(f"gala_leaf_{side}", 600, 42, 2100), x=sgn * 300, y=-71),
        *CHALK)
    slit = s3d.material(
        s3d.at(s3d.box(f"gala_slit_{side}", 160, 8, 1700), x=sgn * 300, y=-96, z=1100),
        *GLASS)
    pull = s3d.material(
        s3d.at(s3d.box(f"gala_pull_{side}", 40, 20, 260), x=sgn * 70, y=-90, z=1050),
        *BRASS)
    return s3d.group(f"gala_leaf_{side}_grp", leaf, slit, pull)


def build():
    panel_left = s3d.material(s3d.at(s3d.box("panel_left", 900, 200, 3000), x=-1050),
                              *CHALK)
    panel_right = s3d.material(s3d.at(s3d.box("panel_right", 900, 200, 3000), x=1050),
                               *CHALK)
    lintel = s3d.material(s3d.at(s3d.box("lintel", 1200, 200, 900), z=2100), *CHALK)

    leaf_l = _leaf("l")
    leaf_r = _leaf("r")
    s3d.joint("gala_hinge_l", leaf_l, on=s3d.bbox(panel_left, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 90))
    s3d.joint("gala_hinge_r", leaf_r, on=s3d.bbox(panel_right, "-X-Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("ss_door_double", panel_left, panel_right, lintel, leaf_l, leaf_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_door_double_3x0.2x3.glb")
