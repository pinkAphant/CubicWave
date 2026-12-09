"""Arched-back inflatable black cat with glowing eyes and orange bow."""
import sand3d as s3d

FABRIC = ("fabric", "#1F2228")
EYE = ("light", "#6EFF3B")
BOW = ("fabric", "#E86A1E")


def build():
    parts = []
    with s3d.facets(10):
        body = s3d.at(s3d.material(s3d.sphere("cat_body", 780), *FABRIC), z=0)
        head = s3d.at(s3d.material(s3d.sphere("cat_head", 520), *FABRIC), y=-120, z=620)
        tail = s3d.at(s3d.material(s3d.cylinder("curved_tail", 120, 920), *FABRIC), x=320, y=120, z=120, ry=-20)
        parts.extend([body, head, tail])
        for side in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cone(f"pointed_ear_{side}", 180, 260, d2=20), *FABRIC), x=side * 150, y=-120, z=1050))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"glowing_eye_{side}", 70), *EYE), x=side * 105, y=-350, z=850))
        parts.append(s3d.at(s3d.material(s3d.box("orange_neck_bow", 220, 70, 100), *BOW), y=-330, z=650))
    return s3d.assembly("sd_yard_inflatable_black_cat_arched", *parts)
