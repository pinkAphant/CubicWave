"""Silver roast turkey platter with golden-brown ceramic turkey and parsley."""
import sand3d as s3d

CHROME = ("chrome", "#CFD8E0")
TURKEY = ("ceramic", "#A85E24")
LEAF = ("leaf", "#4E7A32")

PLATTER_W = 480
PLATTER_D = 340
PLATTER_H = 28


def build():
    parts = []
    with s3d.facets(12):
        platter = s3d.extrude("scalloped_silver_platter", s3d.ellipse(PLATTER_W, PLATTER_D), PLATTER_H)
        parts.append(s3d.at(s3d.material(platter, *CHROME), z=0))

    with s3d.facets(10):
        body = s3d.at(s3d.material(s3d.sphere("roast_turkey_body", 210), *TURKEY), z=24)
        parts.append(body)
        for i, sx in enumerate((-1, 1)):
            drum = s3d.at(s3d.material(s3d.cone(f"tied_drumstick_{i}", 74, 110, d2=32), *TURKEY), x=sx * 96, y=-44, z=48, ry=sx * 28)
            parts.append(drum)
            tie = s3d.at(s3d.material(s3d.cylinder(f"drumstick_tie_{i}", 36, 14), *LEAF), x=sx * 124, y=-44, z=126)
            parts.append(tie)

    with s3d.facets(6):
        for i, (gx, gy) in enumerate(((-120, 60), (120, 60), (0, 110))):
            sprig = s3d.at(s3d.material(s3d.sphere(f"parsley_garnish_{i}", 42), *LEAF), x=gx, y=gy, z=24)
            parts.append(sprig)

    return s3d.assembly("sd_turkey_platter_silver_roast_garnished", *parts)
