"""curtain_drape_sheer_2400 — wide patio-door sheer linen draped curtains.

2460x145x2260mm, wall back at +Y, front at -Y. Turned oak pole rod with oak
dome finials (pole bottom at z=2200, oak #A67948); left/right airy translucent
linen drape panels (9 abutting 14mm-thick soft folds per side spanning
1080mm wide x 2180mm tall, fabric #F2EDE3, ring headers on the pole) gliding
via s3d.joint('curtain_l', ...) axis -X and s3d.joint('curtain_r', ...) axis
X, range (0, 880).
"""
import sand3d as s3d

W, T, H = 2460, 145, 2260
OAK = ("oak", "#A67948")
FABRIC = ("fabric", "#F2EDE3")

PANEL_W = 1080
FOLDS = 9
PITCH = 120


def panel(name, sign):
    parts = []
    base = -PANEL_W if sign < 0 else 0
    for i in range(FOLDS):
        xc = base + PITCH / 2 + i * PITCH
        yc = -64 + 10 * i
        parts.append(s3d.material(
            s3d.at(s3d.box(name + "_fold_%d" % i, PITCH + 8, 16, 2204),
                   x=xc, y=yc, z=(i % 2) * 6), *FABRIC,
        ))
    return s3d.group(name, *parts)


def build():
    with s3d.facets(12):
        pole = s3d.material(
            s3d.at(s3d.cylinder("oak_pole", 30, W - 230), x=-(W - 230) / 2,
                   z=2215, ry=90), *OAK,
        )
    necks, domes = [], []
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        with s3d.facets(12):
            necks.append(s3d.material(
                s3d.at(s3d.cylinder("finial_neck_" + tag, 24, 90),
                       x=sx * 1110 - (90 if sx < 0 else 0), z=2215, ry=90), *OAK,
            ))
            domes.append(s3d.material(
                s3d.at(s3d.dome("finial_dome_" + tag, 60, 45), x=sx * 1197,
                       z=2215), *OAK,
            ))

    pl = panel("curtain_left", -1)
    pr = panel("curtain_right", +1)
    s3d.joint("curtain_l", pl, on=s3d.bbox(pole, "-Z"),
              kind="prismatic", axis="-X", range=(0, 880))
    s3d.joint("curtain_r", pr, on=s3d.bbox(pole, "-Z"),
              kind="prismatic", axis="X", range=(0, 880))

    rings = []
    for i, xc in enumerate((-1020, -780, -540, 540, 780, 1020)):
        with s3d.facets(6):
            rings.append(s3d.material(
                s3d.at(s3d.torus("header_ring_%d" % i, 40, 10), x=xc, y=0,
                       z=2210), *OAK,
            ))

    parts = [pole] + necks + domes + [pl, pr] + rings
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        arm = s3d.material(
            s3d.at(s3d.box("bracket_arm_" + tag, 28, 63, 14), x=sx * 1000,
                   y=16, z=2210), *OAK,
        )
        plate = s3d.material(
            s3d.at(s3d.box("bracket_plate_" + tag, 28, 26, 34), x=sx * 1000,
                   y=60, z=2222), *OAK,
        )
        parts.extend((arm, plate))
    return s3d.assembly("curtain_drape_sheer_2400", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_drape_sheer_2400.glb")
