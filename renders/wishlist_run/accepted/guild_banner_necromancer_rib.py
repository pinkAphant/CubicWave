"""Necromancer Rib-Cross Standard 680x460x2260 mm seated at z=0: dark bone-lashed pole with skull finial suspending a violet shroud."""
import sand3d as s3d

STEEL = ("steel", "#282A30")
BONE = ("plastic", "#DFD8C8")
VELVET = ("fabric", "#382048")
TRIM = ("fabric", "#6A3E8C")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth", 340, 60), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole", 48, 2080), *STEEL), z=60))
        parts.append(s3d.at(s3d.material(s3d.sphere("skull_finial", 120), *BONE), z=2140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("crossbar", 32, 680), *STEEL), x=-340, z=1960, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("shroud", 480, 24, 1280), *VELVET), y=-24, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("shroud_hem", 500, 30, 60), *TRIM), y=-24, z=660))
    return s3d.assembly("guild_banner_necromancer_rib", *parts)
