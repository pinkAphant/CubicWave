"""Charming collectible cabin snow globe on walnut pedestal (130 mm dia x 174 mm)."""
import sand3d as s3d

WALNUT = ("walnut", "#5E3B20")
BRASS = ("brass", "#D8AB4E")
GLASS = ("glass", "#DCEFF5")
SNOW = ("snow", "#F5F7FA")
RED = ("painted_metal", "#B5342C")
LIGHT = ("light", "#FFD95A")
LEAF = ("leaf", "#2F6B41")


def build():
    parts = []
    with s3d.facets(16):
        base1 = s3d.at(s3d.cylinder("turned_base_low", 126, 26), z=0)
        parts.append(s3d.material(base1, *WALNUT))
        base2 = s3d.at(s3d.cylinder("turned_base_mid", 112, 20), z=26)
        parts.append(s3d.material(base2, *WALNUT))
        base3 = s3d.at(s3d.cylinder("turned_base_top", 100, 16), z=46)
        parts.append(s3d.material(base3, *WALNUT))
        plaque = s3d.at(s3d.box("brass_nameplate", 44, 10, 16), y=58, z=34)
        parts.append(s3d.material(plaque, *BRASS))
        # snow hill as a cone rising from the globe floor
        hill = s3d.at(s3d.cone("snow_hill_mound", 40, 36, d2=4), z=62)
        parts.append(s3d.material(hill, *SNOW))
        cabin = s3d.at(s3d.box("red_cabin", 34, 26, 24), x=-6, y=2, z=94)
        parts.append(s3d.material(cabin, *RED))
        roof = s3d.at(s3d.wedge("cabin_roof", 46, 34, 16, top=0), x=-6, y=2, z=118)
        parts.append(s3d.material(roof, *WALNUT))
        win = s3d.at(s3d.box("glowing_window", 12, 10, 12), x=-6, y=16, z=102)
        parts.append(s3d.material(win, *LIGHT))
        pine1 = s3d.at(s3d.cone("pine_cone_0", 16, 26), x=12, y=-5, z=70)
        parts.append(s3d.material(pine1, *LEAF))
        pine2 = s3d.at(s3d.cone("pine_cone_1", 14, 22), x=-10, y=6, z=70)
        parts.append(s3d.material(pine2, *LEAF))
        globe = s3d.at(s3d.sphere("clear_glass_globe", 116), z=58)
        parts.append(s3d.material(globe, *GLASS))
    return s3d.assembly("decor_snow_globe_cabin", *parts)
