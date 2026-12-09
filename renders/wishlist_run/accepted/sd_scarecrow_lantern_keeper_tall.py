"""Lantern Keeper tall scarecrow sentinel with dangling arm lantern (960x420x1960 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#4E3220")
CLOAK = ("fabric", "#2C2B30")
STRAW = ("pine", "#D4AD58")
STEEL = ("steel", "#262A30")
GLOW = ("light", "#FFA02E")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_mound", 420, 90), *WALNUT), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("main_pole", 72, 1870), *WALNUT), z=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossbar", 44, 960), *WALNUT), x=-480, y=20, z=1320, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cone("cloak_skirt", 420, 760, d2=180), *CLOAK), z=220))
        parts.append(s3d.at(s3d.material(s3d.cylinder("straw_collar", 220, 110), *STRAW), z=980))
        parts.append(s3d.at(s3d.material(s3d.sphere("burlap_head", 210), *STRAW), z=1090))
        parts.append(s3d.at(s3d.material(s3d.box("lantern_cage", 110, 110, 160), *STEEL), x=420, y=20, z=1120))
        parts.append(s3d.at(s3d.material(s3d.sphere("lantern_core", 76), *GLOW), x=420, y=20, z=1160))
    return s3d.assembly("sd_scarecrow_lantern_keeper_tall", *parts)
