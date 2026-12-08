"""Carved stone Inari kitsune fox guardian seated at z=0."""
import sand3d as s3d

STONE = ("concrete", "#8c8e8c")
RED = ("fabric", "#d62424")
GOLD = ("brass", "#d4a446")


def build():
    parts = []
    # Stepped concrete plinth (440 x 620 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("plinth_lower", 440, 620, 120), *STONE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_upper", 360, 520, 100), *STONE), z=120))

    # Seated stone fox body (z=220..620)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("fox_body", 280, 400, d2=180), *STONE), z=220))
        parts.append(s3d.at(s3d.material(s3d.sphere("fox_head", 180), *STONE), y=-40, z=580))
        parts.append(s3d.at(s3d.material(s3d.cone("fox_snout", 110, 120, d2=24), *STONE), y=-110, z=620, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cone("fox_ear_l", 64, 110, d2=12), *STONE), x=-52, y=-20, z=700))
        parts.append(s3d.at(s3d.material(s3d.cone("fox_ear_r", 64, 110, d2=12), *STONE), x=52, y=-20, z=700))
        # Curved bushy tail rising behind
        parts.append(s3d.at(s3d.material(s3d.cylinder("fox_tail", 110, 340), *STONE), y=140, z=260, rx=-25))
        parts.append(s3d.at(s3d.material(s3d.sphere("fox_tail_tip", 120), *STONE), y=280, z=540))

    # Red fabric bib tied around neck
    parts.append(s3d.at(s3d.material(s3d.box("fox_bib", 160, 40, 140), *RED), y=-100, z=520))

    # Front paws holding golden key
    parts.append(s3d.at(s3d.material(s3d.box("fox_paw_l", 56, 120, 56), *STONE), x=-56, y=-140, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("fox_paw_r", 56, 120, 56), *STONE), x=56, y=-140, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("inari_key", 24, 24, 160), *GOLD), y=-180, z=260))

    return s3d.assembly("wf_jp_komainu_fox_statue", *parts)
