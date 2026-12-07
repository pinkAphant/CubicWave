"""curtain_drape_bedroom_1400 — bedroom pleated draped curtains on brass rod.

1460x145x2120mm, wall back at +Y, room face at -Y. Brass wall-bracketed rod
with spherical finials (top z=2120, brass #CCA03D); left/right pleated fabric
drape panels (6 overlapping 20mm-thick vertical fold prisms per side spanning
660mm wide x 2050mm tall with staggered z bases, fabric #4F687D) parting via
s3d.joint('curtain_l', ...) axis -X and s3d.joint('curtain_r', ...) axis X,
range (0, 480).
"""
import sand3d as s3d

W, T, H = 1460, 145, 2120
BRASS = ("brass", "#CCA03D")
FABRIC = ("fabric", "#4F687D")

PANEL_W = 660
FOLDS = 6
PITCH = 110


def panel(name, sign):
    parts = []
    base = -PANEL_W if sign < 0 else 0
    for i in range(FOLDS):
        xc = base + PITCH / 2 + i * PITCH
        yc = -64 + 13 * i
        parts.append(s3d.material(
            s3d.at(s3d.box(name + "_fold_%d" % i, PITCH + 8, 20, 2050),
                   x=xc, y=yc, z=(i % 2) * 6), *FABRIC,
        ))
    return s3d.group(name, *parts)


def build():
    with s3d.facets(12):
        rod = s3d.material(
            s3d.at(s3d.cylinder("brass_rod", 24, W - 100), x=-(W - 100) / 2,
                   z=2060, ry=90), *BRASS,
        )
        finial_l = s3d.material(
            s3d.at(s3d.sphere("finial_l", 72), x=-(W / 2 - 36), z=2048),
            *BRASS,
        )
        finial_r = s3d.material(
            s3d.at(s3d.sphere("finial_r", 72), x=(W / 2 - 36), z=2048),
            *BRASS,
        )
    pl = panel("curtain_left", -1)
    pr = panel("curtain_right", +1)
    s3d.joint("curtain_l", pl, on=s3d.bbox(rod, "-Z"),
              kind="prismatic", axis="-X", range=(0, 480))
    s3d.joint("curtain_r", pr, on=s3d.bbox(rod, "-Z"),
              kind="prismatic", axis="X", range=(0, 480))

    parts = [rod, finial_l, finial_r, pl, pr]
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        arm = s3d.material(
            s3d.at(s3d.box("bracket_arm_" + tag, 28, 58, 10), x=sx * 656,
                   y=19, z=2042), *BRASS,
        )
        plate = s3d.material(
            s3d.at(s3d.box("bracket_plate_" + tag, 28, 26, 34), x=sx * 656,
                   y=59, z=2026), *BRASS,
        )
        parts.extend((arm, plate))
    return s3d.assembly("curtain_drape_bedroom_1400", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_drape_bedroom_1400.glb")
