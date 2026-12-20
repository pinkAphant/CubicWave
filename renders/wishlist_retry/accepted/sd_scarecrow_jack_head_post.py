"""Pumpkin-headed scarecrow on wooden post seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#63442B")
ROCK = ("rock", "#5D6063")
COAT = ("fabric", "#8B3A24")
STRAW = ("pine", "#CFA754")
GLOW = ("light", "#FF841E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("rock_base", 380, 120), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_post", 110, 1730), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cross_arm", 70, 1100), *OAK), x=-550, y=0, z=1280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_cuff_l", 110, 120), *STRAW), x=-540, z=1280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_cuff_r", 110, 120), *STRAW), x=420, z=1280, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("coat_torso", 420, 560, d2=260), *COAT), z=720))
        parts.append(s3d.at(s3d.material(s3d.sphere("pumpkin_head", 340), *GLOW), z=1280))
    return s3d.assembly("sd_scarecrow_jack_head_post", *parts)
