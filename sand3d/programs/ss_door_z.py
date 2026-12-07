"""ss_door_z — the Z-Portal: twin sliders that split a glowing Z seam.

Envelope: 3000 x 200 x 3000 (X in [-1500, +1500], Y in [-100, +100], Z in [0, 3000]).
Panels (900 wide) + lintel frame the 1200 x 2100 walkthrough. Two 600 x 40 x 2100
slider leaves (chalk, slate inner edges) close the opening; teal emissive Z bars
(top bar, stepped diagonal, bottom bar) are mounted on the leaves' front faces —
half the Z per leaf — so the closed door reads as one glowing Z and the open
door splits it apart. s3d.joint z_slide_l / z_slide_r: prismatic along -X / X,
0..600 mm each (shoji precedent), masses 30 kg per leaf. The sliders are moving
bodies (hull colliders); the wall statics are implicit boxes and the walkthrough
core stays clear.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD", 0.9)
SLATE = ("painted_metal", "#23282D")
TEAL = ("light", "#16A89B")


def _bar(name, x, z, w, h):
    return s3d.at(s3d.box(name, w, 10, h), x=x, y=-95, z=z)


def _slider(side):
    """One leaf: chalk slab + slate inner edge + half of the glowing Z."""
    sgn = -1 if side == "l" else 1
    x0 = -300 if side == "l" else 300
    leaf = s3d.material(
        s3d.at(s3d.box(f"z_leaf_{side}", 600, 40, 2100), x=sgn * 300, y=-70),
        *CHALK)
    edge = s3d.material(
        s3d.at(s3d.box(f"z_edge_{side}", 30, 40, 2100), x=sgn * 15, y=-70),
        *SLATE)
    bars = s3d.material(_bar(f"z_bar_top_{side}", x0 + sgn * 175, 1800, 350, 90), *TEAL, emission=1.0)
    diag = [
        s3d.material(_bar(f"z_bar_d1_{side}", x0 + sgn * 250, 1450, 180, 200), *TEAL, emission=1.0),
        s3d.material(_bar(f"z_bar_d2_{side}", x0 + sgn * 100, 1150, 180, 200), *TEAL, emission=1.0),
        s3d.material(_bar(f"z_bar_d3_{side}", x0 + sgn * -50, 850, 180, 200), *TEAL, emission=1.0),
    ]
    bot = s3d.material(_bar(f"z_bar_bot_{side}", x0 + sgn * 175, 600, 350, 90), *TEAL, emission=1.0)
    return s3d.group(f"z_slider_{side}", leaf, edge, bars, *diag, bot)


def build():
    panel_left = s3d.material(s3d.at(s3d.box("panel_left", 900, 200, 3000), x=-1050),
                              *CHALK)
    panel_right = s3d.material(s3d.at(s3d.box("panel_right", 900, 200, 3000), x=1050),
                               *CHALK)
    lintel = s3d.material(s3d.at(s3d.box("lintel", 1200, 200, 900), z=2100), *CHALK)

    leaf_l = _slider("l")
    leaf_r = _slider("r")
    s3d.joint("z_slide_l", leaf_l, on=s3d.bbox(panel_left, "+X-Z"),
              kind="prismatic", axis="-X", range=(0, 600))
    s3d.joint("z_slide_r", leaf_r, on=s3d.bbox(panel_right, "-X-Z"),
              kind="prismatic", axis="X", range=(0, 600))

    return s3d.assembly("ss_door_z", panel_left, panel_right, lintel, leaf_l, leaf_r)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_door_z_3x0.2x3.glb")
