"""curtain_drape_velvet_1900 — floor-length emerald velvet draped curtains.

1960x155x2320mm, wall back at +Y, front at -Y. Matte steel pole rod with
drum finials at z=2260 (steel #2B2F34); left/right rich pleated velvet drape
curtains (8 abutting 18mm-thick pleats per side spanning 800mm x 2250mm,
velvet #265448, ring headers) sliding via s3d.joint('curtain_l', ...) axis -X
and s3d.joint('curtain_r', ...) axis X, range (0, 680).
"""
import sand3d as s3d

W, T, H = 1960, 155, 2320
STEEL = ("steel", "#2B2F34")
VELVET = ("velvet", "#265448")

ROD_Z = 2260
PANEL_W = 800
PLEATS = 8
PITCH = 100


def panel(name, sign):
    parts = []
    base = -PANEL_W if sign < 0 else 0
    for i in range(PLEATS):
        xc = base + PITCH / 2 + i * PITCH
        yc = -70 + 11 * i
        parts.append(s3d.material(
            s3d.at(s3d.box(name + "_pleat_%d" % i, PITCH + 8, 20, 2250),
                   x=xc, y=yc, z=(i % 2) * 6), *VELVET,
        ))
    return s3d.group(name, *parts)


def build():
    caps = []
    with s3d.facets(10):
        pole = s3d.material(
            s3d.at(s3d.cylinder("steel_pole", 28, W - 100), x=-(W - 100) / 2,
                   z=ROD_Z, ry=90), *STEEL,
        )
        for sx in (-1, 1):
            caps.append(s3d.material(
                s3d.at(s3d.cylinder("drum_cap_%s" % ("l" if sx < 0 else "r"),
                                    52, 60), x=920 if sx > 0 else -980,
                       z=ROD_Z, ry=90), *STEEL,
            ))
    pl = panel("curtain_left", -1)
    pr = panel("curtain_right", +1)
    s3d.joint("curtain_l", pl, on=s3d.bbox(pole, "-Z"),
              kind="prismatic", axis="-X", range=(0, 680))
    s3d.joint("curtain_r", pr, on=s3d.bbox(pole, "-Z"),
              kind="prismatic", axis="X", range=(0, 680))

    rings = []
    for i, xc in enumerate((-700, -300, 300, 700)):
        with s3d.facets(6):
            rings.append(s3d.material(
                s3d.at(s3d.torus("header_ring_%d" % i, 38, 10), x=xc, y=0,
                       z=ROD_Z - 5), *STEEL,
            ))

    parts = [pole] + caps + [pl, pr] + rings
    for sx in (-1, 1):
        tag = "l" if sx < 0 else "r"
        arm = s3d.material(
            s3d.at(s3d.box("bracket_arm_" + tag, 28, 72, 50), x=sx * 956,
                   y=16, z=2240), *STEEL,
        )
        plate = s3d.material(
            s3d.at(s3d.box("bracket_plate_" + tag, 28, 26, 34), x=sx * 956,
                   y=63, z=2286), *STEEL,
        )
        parts.extend((arm, plate))
    return s3d.assembly("curtain_drape_velvet_1900", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/curtain_drape_velvet_1900.glb")
