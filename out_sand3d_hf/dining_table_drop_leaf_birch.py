"""Birch trestle dining table with two hinged drop leaves, 1400x820x750 mm."""
import sand3d as s3d

W, D, H = 1400, 820, 750
BIRCH = ("birch", "#D4B485")
EDGE = ("birch", "#B68E5E")
BRASS = ("brass", "#B88B43")


def _b(name, w, d, h, mat=BIRCH, x=0, y=0, z=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat), x=x, y=y, z=z)


def _leg(name, x, y):
    low = s3d.at(s3d.rect(52, 52), z=0)
    high = s3d.at(s3d.rect(76, 76), z=660)
    return s3d.at(s3d.material(s3d.loft(name, low, high), *BIRCH), x=x, y=y)


def build():
    p = []
    for i, (x, y) in enumerate(((-230, -340), (230, -340), (-230, 340), (230, 340))):
        p.append(_leg(f"tapered_square_leg_{i}", x, y))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"end_apron_{tag}", 40, 690, 128, EDGE, x=sx * 255, z=590))
        p.append(_b(f"low_trestle_foot_{tag}", 90, 740, 45, EDGE, x=sx * 230, z=80))
    for sy, tag in ((-1, "front"), (1, "rear")):
        p.append(_b(f"slim_center_apron_{tag}", 470, 34, 118, EDGE, y=sy * 355, z=600))
    p.append(_b("trestle_stretcher", 500, 70, 80, EDGE, z=180))
    for sx, tag in ((-1, "l"), (1, "r")):
        p.append(_b(f"side_stretcher_{tag}", 50, 680, 60, EDGE, x=sx * 230, z=190))
    top = _b("fixed_center_top_slab", 600, 820, 32, z=718)
    p.append(top)

    for sx, tag, axis in ((-1, "l", "-Y"), (1, "r", "Y")):
        leaf = s3d.chamfer(s3d.box(f"drop_leaf_{tag}", 400, 820, 32), 5)
        leaf = s3d.at(s3d.material(leaf, *BIRCH), x=sx * 500, z=718)
        support = s3d.material(s3d.wire(f"folding_support_{tag}", [(sx * 250, -300, 520), (sx * 510, -300, 700), (sx * 650, -300, 700)], 24), *EDGE)
        hinges = []
        for j, yy in enumerate((-270, 0, 270)):
            with s3d.facets(8):
                hinges.append(s3d.at(s3d.material(s3d.cylinder(f"leaf_{tag}_hinge_{j}", 18, 90), *BRASS), x=sx * 300, y=yy, z=740, rx=90))
        group = s3d.group(f"leaf_{tag}_group", leaf, support, *hinges)
        s3d.joint(f"leaf_{tag}", group, on=s3d.bbox(top, "-X+Z" if sx < 0 else "+X+Z"), kind="revolute", axis=axis, range=(0, 90))
        p.append(group)
    return s3d.assembly("dining_table_drop_leaf_birch", *p)
