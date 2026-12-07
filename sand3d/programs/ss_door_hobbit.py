"""ss_door_hobbit — the Burrow Door: a round fairy-lit door in a full wall wall.

Envelope: 3000 x 200 x 3000 (X in [-1500, +1500], Y in [-100, +100], Z in [0, 3000]).
Panels (900 wide) + lintel (z 2100..3000) frame a full-height 1200 x 2100 opening;
four poly-extruded spandrels fill the rectangle corners around the round door, so
the silhouette reads as a circular portal tangent to the floor. The Burrow Door
itself: an 18-gon disc d=1200 (y -100..-40) built as six alternating wood-tone
annular sectors, one amber fairy-light sector, a dark hub, and a brass pull knob
on the inner face (y -40..-10). s3d.joint hobbit_hinge on bbox(panel_left, "+X-Z"),
revolute about Z, 0..90 degrees outward; the disc's left rim sits exactly on the
panel face, so the positive range swings it open cleanly. mass 35 kg. The disc's
engine-derived hull is larger than the usual 28-tri octagon hull — documented in
the report (visual fidelity for the round shape wins; still a trivial collider).
"""
import math

import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD", 0.9)
WOOD_A = ("painted_metal", "#C98A4B")
WOOD_B = ("painted_metal", "#8A5A2E")
WOOD_D = ("painted_metal", "#3A2C1E")
BRASS = ("brass", "#C9A24A")
FAE = ("light", "#FFD28A")

OUTER, INNER, THICK = 600.0, 130.0, 60

PIECE_META = {
    "colliderMode": "box",
    "no_collider": ["spandrel_bl", "spandrel_br", "spandrel_tl", "spandrel_tr"],
}


def sectors():
    """Six annular wood sectors + amber fairy sector + dark hub, y -100..-40."""
    segs = []
    hues = [WOOD_A, WOOD_B, WOOD_A, FAE, WOOD_A, WOOD_B]
    for i in range(6):
        a0, a1 = math.radians(60 * i), math.radians(60 * (i + 1))
        poly = s3d.poly([
            (OUTER * math.cos(a0), OUTER * math.sin(a0)),
            (OUTER * math.cos(a1), OUTER * math.sin(a1)),
            (INNER * math.cos(a1), INNER * math.sin(a1)),
            (INNER * math.cos(a0), INNER * math.sin(a0)),
        ])
        seg = s3d.extrude(f"door_sector_{i}", poly, THICK)
        if i == 3:
            s3d.material(seg, *hues[i], emission=0.8)
        else:
            s3d.material(seg, *hues[i])
        segs.append(s3d.at(seg, rx=90, y=-40, z=600))
    hub = s3d.material(s3d.extrude("door_hub", s3d.polygon(8, 260), THICK), *WOOD_D)
    segs.append(s3d.at(hub, rx=90, y=-40, z=600))
    knob = s3d.material(s3d.extrude("door_knob", s3d.polygon(8, 140), 30), *BRASS)
    segs.append(s3d.at(knob, rx=90, y=-10, z=600))       # inner-face pull, y -40..-10
    return s3d.group("burrow_leaf", *segs)


def build():
    panel_left = s3d.material(s3d.at(s3d.box("panel_left", 900, 200, 3000), x=-1050),
                              *CHALK)
    panel_right = s3d.material(s3d.at(s3d.box("panel_right", 900, 200, 3000), x=1050),
                               *CHALK)
    lintel = s3d.material(s3d.at(s3d.box("lintel", 1200, 200, 900), z=2100), *CHALK)

    # spandrels fill the opening rectangle corners around the tangent circle
    A, B, C = (600, 2100), (600, 1400), (424, 1824)
    D, E, F, G = (158, 1971), (0, 2100), (-600, 2100), (-424, 1824)
    H2, I2, J2, K2 = (-600, 1400), (-600, 0), (0, 0), (-300, 80)
    L2, M2, N2, O2 = (-520, 300), (600, 0), (300, 80), (520, 300)
    tr = s3d.extrude("spandrel_tr", s3d.poly([A, B, C, D, E]), 200)
    tl = s3d.extrude("spandrel_tl", s3d.poly([E, (-158, 1971), G, H2, F]), 200)
    bl = s3d.extrude("spandrel_bl", s3d.poly([H2, I2, J2, K2, L2]), 200)
    br = s3d.extrude("spandrel_br", s3d.poly([B, O2, N2, J2, M2]), 200)
    for name, part in (("tr", tr), ("tl", tl), ("bl", bl), ("br", br)):
        s3d.material(part, *CHALK)
    spandrels = [s3d.at(tr, rx=90, y=100), s3d.at(tl, rx=90, y=100),
                 s3d.at(bl, rx=90, y=100), s3d.at(br, rx=90, y=100)]

    leaf = sectors()
    s3d.joint("hobbit_hinge", leaf, on=s3d.bbox(panel_left, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 90))

    return s3d.assembly("ss_door_hobbit", panel_left, panel_right, lintel,
                        *spandrels, leaf)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_door_hobbit_3x0.2x3.glb")
