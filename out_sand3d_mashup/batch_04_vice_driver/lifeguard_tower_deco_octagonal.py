"""Octagonal Art-Deco Miami Beach lifeguard watchtower (2600x2600x4300mm)."""
import sand3d as s3d

PRI = ("pine", "#F4F6F8")
SEC = ("painted_metal", "#38B6FF")
TRIM = ("painted_metal", "#FF5DA2")
ACC = ("plastic", "#FFD166")
WOOD = ("oak", "#8D623C")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Octagonal Art-Deco Miami Beach watchtower on stilts
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stilt_1", 150, 1640), *WOOD), x=-740, y=-740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stilt_2", 150, 1640), *WOOD), x=-740, y=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stilt_3", 150, 1640), *WOOD), x=740, y=-740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stilt_4", 150, 1640), *WOOD), x=740, y=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("deck_oct_5", 2560, 140), *SEC), z=1600))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cabin_low_6", 1900, 960), *PRI), z=1740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("window_band_7", 1840, 760), *GLASS), z=2700))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roof_eave_8", 2560, 120), *TRIM), z=3460))
        parts.append(s3d.at(s3d.material(s3d.cone("roof_cap_9", 2520, 640, d2=260), *SEC), z=3580))
    parts.append(s3d.at(s3d.material(s3d.torus("lifebuoy_10", 420, 76), *ACC), y=-960, z=2100, rx=90))
    return s3d.assembly("lifeguard_tower_deco_octagonal", *parts)
