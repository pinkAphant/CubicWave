"""Inverted pyramid sheet-metal rainwater hopper over concrete cistern 1580x1580x2140 mm."""
import sand3d as s3d

BASE = ("concrete", "#7A7C7E")
HOPPER = ("painted_metal", "#606C74")
FRAME = ("steel", "#3D4248")
TAP = ("brass", "#B8903C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("cistern_base", 1260, 1260, 860), *BASE), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("inv_hopper", 560, 1020, d2=1520), *HOPPER), z=860))
    parts.append(s3d.at(s3d.material(s3d.box("spigot", 64, 150, 64), *TAP), y=-630, z=280))
    return s3d.assembly("water_pyramid_sheet", *parts)
