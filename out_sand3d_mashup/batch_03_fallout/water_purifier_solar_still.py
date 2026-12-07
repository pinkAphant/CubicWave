"""Sloped-glass wasteland desert solar desalination still (1680x1240x1320mm)."""
import sand3d as s3d

MAIN = ("painted_metal", "#6E5E48")
TRIM = ("painted_metal", "#3E4448")
STEEL = ("steel", "#2E3238")
GLASS = ("glass", "#D8F4FA")
WATER = ("light", "#62E8FF")
COPPER = ("copper", "#B86E3C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("still_basin", 1680, 1240, 380), *MAIN), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("water_pool", 1540, 1100, 80), *WATER), z=310))
    parts.append(s3d.at(s3d.material(s3d.wedge("glass_canopy", 1620, 1180, 940, top=160), *GLASS), z=380))
    parts.append(s3d.at(s3d.material(s3d.box("trough_out", 1560, 120, 120), *TRIM), y=-680, z=240))
    return s3d.assembly("water_purifier_solar_still", *parts)
