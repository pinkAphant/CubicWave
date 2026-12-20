"""Frost Giant Ice Totem 820x760x1940 mm: snow base, glass ice pillar, horned brow, glowing heart."""
import sand3d as s3d

SNOW = ("snow", "#e6f2fa")
ICE = ("glass", "#88d4ff")
HEART = ("light", "#b8f0ff")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("snow_mound", 820, 220), z=0), *SNOW))
        parts.append(s3d.material(s3d.at(s3d.cylinder("snow_cap", 620, 120), z=220), *SNOW))
        parts.append(s3d.material(s3d.at(s3d.cylinder("ice_pillar", 420, 1280), z=340), *ICE))
        parts.append(s3d.material(s3d.at(s3d.cylinder("crown_spike", 300, 320), z=1620), *ICE))
    parts.append(s3d.material(s3d.at(s3d.box("horn_brow", 520, 120, 110), y=-230, z=1300), *ICE))
    parts.append(s3d.material(s3d.at(s3d.box("horn_tip_l", 90, 90, 260), x=-260, y=-230, z=1360), *ICE))
    parts.append(s3d.material(s3d.at(s3d.box("horn_tip_r", 90, 90, 260), x=260, y=-230, z=1360), *ICE))
    parts.append(s3d.material(s3d.at(s3d.box("glow_heart", 200, 120, 200), y=-260, z=880), *HEART))
    return s3d.assembly("totem_frost_giant_ice", *parts)
