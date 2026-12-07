"""Antlerless grazing whitetail doe with lowered muzzle, 480x1680x1180 mm."""
import sand3d as s3d

WIDTH = 480
DEPTH = 1680
HEIGHT = 1180
FAWN = ("leather", "#A8784E")
CREAM = ("fabric", "#E5D7B7")
WHITE = ("fabric", "#F3EEE0")
HOOF = ("rubber", "#302D29")
EYE = ("glossy_plastic", "#151718")


def build():
    parts = []
    for x, side in ((-112, "left"), (112, "right")):
        for y, end in ((-245, "front"), (405, "rear")):
            leg = s3d.loft(f"slender_{end}_leg_{side}",
                           s3d.at(s3d.rect(42, 48), x=x, y=y, z=45),
                           s3d.at(s3d.rect(58, 68), x=x, y=y + (35 if end == "rear" else 0), z=430),
                           s3d.at(s3d.rect(82, 98), x=x, y=y + (20 if end == "rear" else 0), z=765))
            parts.append(s3d.material(leg, *FAWN))
            parts.append(s3d.at(s3d.material(s3d.box(f"dark_hoof_{end}_{side}", 58, 82, 45), *HOOF), x=x, y=y - 10, z=0))
    with s3d.facets(8):
        body = s3d.loft("trim_fawn_body",
                        s3d.at(s3d.ellipse(240, 570), y=95, z=650),
                        s3d.at(s3d.ellipse(320, 760), y=80, z=790),
                        s3d.at(s3d.ellipse(285, 700), y=95, z=1040),
                        s3d.at(s3d.ellipse(190, 520), y=80, z=1120))
    parts.append(s3d.material(body, *FAWN))
    parts.append(s3d.at(s3d.material(s3d.box("cream_belly", 210, 500, 55), *CREAM), y=65, z=635))
    parts.append(s3d.at(s3d.material(s3d.wedge("white_rump_wedge", 205, 380, 100), *WHITE), y=650, z=840))
    parts.append(s3d.at(s3d.material(s3d.box("high_withers", 180, 250, 60), *FAWN), y=-190, z=1120))
    neck = s3d.loft("long_neck angled_down_45deg",
                    s3d.at(s3d.rect(175, 190), x=0, y=-275, z=670),
                    s3d.at(s3d.rect(145, 160), x=0, y=-450, z=475),
                    s3d.at(s3d.rect(115, 135), x=0, y=-610, z=290))
    parts.append(s3d.material(neck, *FAWN))
    head = s3d.at(s3d.material(s3d.chamfer(s3d.box("slender_doe_head", 145, 245, 150), 25), *FAWN), y=-630, z=205, rx=25)
    parts.append(head)
    muzzle = s3d.at(s3d.material(s3d.chamfer(s3d.box("grazing_wedge_muzzle", 100, 170, 85), 20), *FAWN), y=-733, z=140, rx=18)
    parts.append(muzzle)
    parts.append(s3d.at(s3d.material(s3d.box("dark_doe_nose", 86, 32, 52), *HOOF), y=-824, z=148))
    for sx, side in ((-1, "left"), (1, "right")):
        ear = s3d.extrude(f"splayed_leaf_ear_{side}", s3d.poly([(-105, 0), (105, 0), (105, 125), (0, 235), (-90, 120)]), 28)
        parts.append(s3d.at(s3d.material(ear, *FAWN), x=sx * 135, y=-565, z=315, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box(f"doe_bead_eye_{side}", 18, 18, 18), *EYE), x=sx * 72, y=-690, z=306))
    return s3d.assembly("wild_forest_deer_doe", *parts)
