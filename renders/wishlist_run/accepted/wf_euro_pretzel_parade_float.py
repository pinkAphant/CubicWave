"""Giant golden pretzel parade float seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2868C4")
WHITE = ("painted_metal", "#F4F6FA")
OAK = ("oak", "#C48244")
SALT = ("ceramic", "#F8F8F2")


def build():
    parts = []
    # Blue-and-white float bed at z=0 (2600 x 1150 x 220)
    bed = s3d.at(s3d.material(s3d.box("float_bed", 2600, 1150, 220), *BLUE), z=0)
    trim = s3d.at(s3d.material(s3d.box("float_bed_trim", 2640, 1190, 60), *WHITE), z=160)
    parts.extend([bed, trim])

    # 1600 mm braided oak pretzel arch (z = 220 .. 2250)
    with s3d.facets(8):
        # Left & right lower loops (d=420, centers at x=+-420, z=220..640)
        for side, cx in [("left", -420), ("right", 420)]:
            loop = s3d.at(
                s3d.material(s3d.torus(f"pretzel_loop_{side}", 420, 120), *OAK),
                x=cx,
                y=0,
                z=430,
                rx=90,
            )
            parts.append(loop)

        # Sweeping upper arch (d=420, centers at x=+-590, z=640..2040)
        for side, cx in [("left", -590), ("right", 590)]:
            arch = s3d.at(
                s3d.material(s3d.torus(f"pretzel_arch_{side}", 420, 120), *OAK),
                x=cx,
                y=0,
                z=1840,
                rx=90,
            )
            parts.append(arch)

        # Top crossing knot bar (z=2040..2250)
        knot = s3d.at(s3d.material(s3d.box("pretzel_knot", 260, 160, 210), *OAK), x=0, y=0, z=2040)
        parts.append(knot)

    # Salt crystal accents on the arch
    for i, (sx, sz) in enumerate([(-590, 1840), (590, 1840), (0, 2140)]):
        salt = s3d.at(s3d.material(s3d.box(f"salt_crystal_{i}", 48, 48, 48), *SALT), x=sx, y=-60, z=sz)
        parts.append(salt)

    return s3d.assembly("wf_euro_pretzel_parade_float", *parts)
