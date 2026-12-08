"""Valentine plush bear holding heart chocolate box and rose bouquet (420x320x360 mm)."""
import sand3d as s3d

FABRIC = ("fabric", "#B8885C")
FABRIC_LIGHT = ("fabric", "#D4A878")
VELVET = ("velvet", "#A8182C")
LEAF = ("leaf", "#C82238")
GOLD = ("brass", "#D8A84E")


def build():
    parts = []
    # Seated faceted teddy bear (z=0..360)
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_body", 220), *FABRIC), z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_head", 160), *FABRIC), z=170))
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_muzzle", 70), *FABRIC_LIGHT), y=-68, z=210))
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_ear_l", 56), *FABRIC), x=-56, z=304))
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_ear_r", 56), *FABRIC), x=56, z=304))
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_paw_l", 64), *FABRIC_LIGHT), x=-90, y=-40, z=110))
        parts.append(s3d.at(s3d.material(s3d.sphere("bear_paw_r", 64), *FABRIC_LIGHT), x=90, y=-40, z=110))

    # Heart chocolate box held in paws
    parts.append(s3d.at(s3d.material(s3d.box("heart_choc_box", 130, 44, 110), *VELVET), y=-110, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("heart_choc_lid", 140, 50, 24), *GOLD), y=-110, z=230))

    # Rose bouquet stem rising to z=360
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rose_stem", 14, 180), *LEAF), x=110, y=-30, z=140))
        parts.append(s3d.at(s3d.material(s3d.sphere("rose_bloom", 64), *LEAF), x=110, y=-30, z=296))
    return s3d.assembly("sd_heart_chocolate_box_bear_bouquet_combo", *parts)
