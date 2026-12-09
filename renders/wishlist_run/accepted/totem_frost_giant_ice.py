"""Frost Giant Ice Totem 820x760x1940 mm seated at z=0: snow mound, glass ice pillar, horned brow, glowing heart."""
import sand3d as s3d

SNOW = ("snow", "#e6f2fa")
ICE = ("glass", "#88d4ff")
HEART = ("light", "#b8f0ff")


def build():
    with s3d.facets(8):
        mound = s3d.at(s3d.material(s3d.cone("snow_mound", 820, 260, d2=520), *SNOW), z=0)
        pillar = s3d.at(s3d.material(s3d.box("ice_pillar", 420, 380, 1240), *ICE), z=260)
        heart = s3d.at(s3d.material(s3d.box("heart_gem", 140, 120, 220), *HEART), y=-190, z=900)
        brow = s3d.at(s3d.material(s3d.box("brow_ridge", 460, 120, 120), *ICE), y=-190, z=1380)
        horn_l = s3d.at(s3d.material(s3d.cone("horn_left", 120, 300, d2=20), *ICE), x=-250, z=1500, ry=20)
        horn_r = s3d.at(s3d.material(s3d.cone("horn_right", 120, 300, d2=20), *ICE), x=250, z=1500, ry=-20)
        crown = s3d.at(s3d.material(s3d.cone("crown_spike", 200, 440, d2=20), *ICE), z=1500)
    return s3d.assembly("totem_frost_giant_ice", mound, pillar, heart, brow, horn_l, horn_r, crown)
