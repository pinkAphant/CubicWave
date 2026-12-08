"""Squishy glowing white silicone cat-shaped bedside nightlight."""
import sand3d as s3d

LIGHT = ("light", "#FFF2C8")
PINK = ("painted_metal", "#F2A7B8")
OAK = ("oak", "#9C6B3B")


def build():
    parts = []
    with s3d.facets(8):
        coaster = s3d.cylinder("oak_charging_coaster", 130, 14)
        parts.append(s3d.at(s3d.material(coaster, *OAK), z=0))

        body = s3d.sphere("glowing_cat_body", 118)
        parts.append(s3d.at(s3d.material(body, *LIGHT), z=14))

        for sx in (-1, 1):
            ear = s3d.cone("pointed_cat_ear", 34, 36, d2=4)
            parts.append(s3d.at(s3d.material(ear, *LIGHT), x=sx * 32, z=112))

        nose = s3d.sphere("tiny_pink_nose", 12)
        parts.append(s3d.at(s3d.material(nose, *PINK), y=-56, z=72))

    return s3d.assembly("cozy_cat_lamp_silicone_glow", *parts)
