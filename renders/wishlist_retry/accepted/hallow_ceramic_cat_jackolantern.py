"""Vintage ceramic black cat perched on carved pumpkin at z=0."""
import sand3d as s3d

ORANGE = ("ceramic", "#ea580c")
BLACK = ("ceramic", "#141619")
GLOW = ("light", "#ffe45e")


def build():
    parts = []
    with s3d.facets(8):
        # Carved pumpkin base seated at z=0
        pumpkin = s3d.at(s3d.sphere("pumpkin_body", 170), z=0)
        parts.append(s3d.material(pumpkin, *ORANGE))
        # Wide-eyed arched black kitten perched on top
        cat_body = s3d.at(s3d.sphere("cat_body", 108), z=118)
        cat_head = s3d.at(s3d.sphere("cat_head", 82), z=190)
        ear_l = s3d.at(s3d.cone("cat_ear_l", 30, 42, d2=8), x=-24, z=248)
        ear_r = s3d.at(s3d.cone("cat_ear_r", 30, 42, d2=8), x=24, z=248)
        parts.extend([
            s3d.material(cat_body, *BLACK),
            s3d.material(cat_head, *BLACK),
            s3d.material(ear_l, *BLACK),
            s3d.material(ear_r, *BLACK),
        ])
        # Glowing cutout face on pumpkin front (-Y)
        eye_l = s3d.at(s3d.box("pumpkin_eye_l", 22, 16, 22), x=-32, y=-76, z=72)
        eye_r = s3d.at(s3d.box("pumpkin_eye_r", 22, 16, 22), x=32, y=-76, z=72)
        mouth = s3d.at(s3d.box("pumpkin_mouth", 64, 16, 16), y=-76, z=30)
        parts.extend([
            s3d.material(eye_l, *GLOW),
            s3d.material(eye_r, *GLOW),
            s3d.material(mouth, *GLOW),
        ])
    return s3d.assembly("hallow_ceramic_cat_jackolantern", *parts)
