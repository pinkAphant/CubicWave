"""Carved Polynesian tiki-totem torch with faceted tiki face and iron fire bowl."""
import sand3d as s3d

OAK = ("oak", "#6B4426")
STEEL = ("steel", "#282C32")
FLAME = ("light", "#FF7A1E")
EYE = ("light", "#FFD166")

WIDTH = 280
DEPTH = 280
HEIGHT = 1750


def build():
    parts = []
    # Weighted oak base seated at z=0
    base = s3d.at(s3d.material(s3d.box("tiki_base", 280, 280, 120), *OAK), z=0)
    parts.append(base)

    # Faceted carved tiki-face post (z=120..1320)
    with s3d.facets(8):
        post = s3d.at(s3d.material(s3d.cylinder("tiki_post", 220, 1200), *OAK), z=120)
        parts.append(post)

    # Carved tiki facial relief (brow, eyes, nose, mouth) protruding on -Y
    brow = s3d.at(s3d.material(s3d.box("tiki_brow", 180, 36, 44), *OAK), y=-104, z=1080)
    mouth = s3d.at(s3d.material(s3d.box("tiki_mouth", 140, 36, 56), *OAK), y=-104, z=820)
    parts.extend([brow, mouth])

    for side, sx in [("left", -48), ("right", 48)]:
        eye = s3d.at(s3d.material(s3d.box(f"tiki_eye_{side}", 44, 36, 44), *EYE), x=sx, y=-106, z=960)
        parts.append(eye)

    nose = s3d.at(s3d.material(s3d.box("tiki_nose", 48, 44, 110), *OAK), y=-114, z=880)
    parts.append(nose)

    # Iron fire bowl (z=1320..1480)
    with s3d.facets(8):
        bowl = s3d.at(s3d.material(s3d.cone("tiki_fire_bowl", 140, 160, d2=260), *STEEL), z=1320)
        parts.append(bowl)

    # Glowing flame tip reaching z=1750
    with s3d.facets(8):
        flame = s3d.at(s3d.material(s3d.cone("tiki_flame", 120, 270, d2=16), *FLAME), z=1480)
        parts.append(flame)

    return s3d.assembly("sd_tiki_torch_tiki_mask_carved_post", *parts)
