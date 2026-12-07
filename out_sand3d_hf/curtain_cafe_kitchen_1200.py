"""curtain_cafe_kitchen_1200 — half-height kitchen cafe curtains on brass rod.

1220x95x760mm, window back at +Y, front at -Y. Slim brass rod with clip
rings at z=720 (brass #CCA03D) carrying left/right pleated gingham-tone cream
and terracotta cotton half-curtains (6 abutting folds per side, h=708mm,
fabric #EFE8DA with bottom border stripe #B85A42) sliding via prismatic
joints curtain_l axis -X and curtain_r axis X, range (0, 380).
"""
import sand3d as s3d

W, T, H = 1220, 95, 760
BRASS = ("brass", "#CCA03D")
FABRIC = ("fabric", "#EFE8DA")
STRIPE = ("fabric", "#B85A42")

ROD_Z = 715
PANEL_W = 522
FOLDS = 6
PITCH = 87


def panel(name, sign):
    parts = []
    base = -PANEL_W if sign < 0 else 0
    for i in range(FOLDS):
        xc = base + PITCH / 2 + i * PITCH
        yc = -30 if i % 2 == 0 else -16
        parts.append(s3d.material(
            s3d.at(s3d.box(name + "_fold_%d" % i, PITCH + 7, 20, 708),
                   x=xc, y=yc, z=0), *FABRIC,
        ))
    parts.append(s3d.material(
        s3d.at(s3d.box(name + "_bottom_stripe", PANEL_W - 16, 20, 90),
               x=sign * PANEL_W / 2, y=-34, z=4), *STRIPE,
    ))
    return s3d.group(name, *parts)


def build():
    with s3d.facets(8):
        rod = s3d.material(
            s3d.at(s3d.cylinder("brass_rod", 14, W - 70), x=-(W - 70) / 2,
                   z=ROD_Z, ry=90), *BRASS,
        )
        knob_l = s3d.material(
            s3d.at(s3d.sphere("rod_end_knob_l", 40), x=-(W / 2 - 20),
                   z=ROD_Z - 25), *BRASS,
        )
        knob_r = s3d.material(
            s3d.at(s3d.sphere("rod_end_knob_r", 40), x=(W / 2 - 20),
                   z=ROD_Z - 25), *BRASS,
        )
    rings = []
    for i in range(4):
        x = (-330, -110, 110, 330)[i]
        with s3d.facets(6):
            rings.append(s3d.material(
                s3d.at(s3d.torus("clip_ring_%02d" % i, 22, 10), x=x, y=0,
                       z=706), *BRASS,
            ))
    pl = panel("curtain_left", -1)
    pr = panel("curtain_right", +1)
    s3d.joint("curtain_l", pl, on=s3d.bbox(rod, "-Z"),
              kind="prismatic", axis="-X", range=(0, 380))
    s3d.joint("curtain_r", pr, on=s3d.bbox(rod, "-Z"),
              kind="prismatic", axis="X", range=(0, 380))

    parts = [rod, knob_l, knob_r, pl, pr] + rings
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        arm = s3d.material(
            s3d.at(s3d.box("bracket_arm_" + tag, 30, 58, 14), x=sx * 575,
                   y=-2, z=ROD_Z - 1), *BRASS,
        )
        plate = s3d.material(
            s3d.at(s3d.box("bracket_plate_" + tag, 30, 26, 34), x=sx * 575,
                   y=38, z=ROD_Z + 11), *BRASS,
        )
        parts.extend((arm, plate))
    return s3d.assembly("curtain_cafe_kitchen_1200", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_cafe_kitchen_1200.glb")
