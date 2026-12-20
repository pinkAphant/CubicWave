"""Straw Scarecrow Combat Target 920x480x1740 mm seated at z=0: crossed pine stake, burlap tunic stuffed with straw, and pumpkin head."""
import sand3d as s3d

PINE = ("pine", "#8C643C")
BURLAP = ("fabric", "#B89A6C")
STRAW = ("pine", "#D4B45E")
PUMPKIN = ("plastic", "#E06820")


def build():
    parts = []
    # Crossed pine stakes (12-gon cylinders, 24 tri each)
    with s3d.facets(12):
        post = s3d.at(s3d.material(s3d.cylinder("main_stake", 72, 1560), *PINE), z=0)
        cross = s3d.at(s3d.material(s3d.cylinder("cross_stake", 60, 1180), *PINE),
                       x=-590, y=40, z=1180, ry=90)
        parts += [post, cross]

    # Burlap tunic torso + straw-stuffed arms
    tunic = s3d.at(s3d.material(s3d.box("burlap_tunic", 420, 220, 560), *BURLAP), z=760)
    parts.append(tunic)
    with s3d.facets(8):
        for i, sx in enumerate((-1, 1)):
            arm = s3d.at(s3d.material(s3d.cylinder(f"straw_arm_{i}", 90, 340), *STRAW),
                         x=sx * 200, z=1240, ry=sx * 90)
            parts.append(arm)

    # Pumpkin head (8-facet sphere) + stem
    with s3d.facets(8):
        head = s3d.at(s3d.material(s3d.sphere("pumpkin_head", 300), *PUMPKIN), z=1320)
        stem = s3d.at(s3d.material(s3d.cylinder("pumpkin_stem", 44, 90), *PINE), z=1600)
    parts += [head, stem]

    return s3d.assembly("training_scarecrow_target", *parts)
