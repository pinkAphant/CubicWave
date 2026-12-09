"""Freestanding floral heart photo backdrop with tripod feet and fabric roses."""
import sand3d as s3d

STEEL = ("steel", "#D4A23E")
PINK = ("fabric", "#F498B8")
RED = ("fabric", "#C81E38")
CREAM = ("fabric", "#F8F4EE")

WIDTH = 1600
DEPTH = 360
HEIGHT = 1750


def build():
    parts = []
    with s3d.facets(8):
        for side, sx in (("left", -1), ("right", 1)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_foot_{side}", 48, 360), *STEEL), x=sx * 620, y=-180, z=24, rx=-90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{side}", 48, 1050), *STEEL), x=sx * 620, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"heart_upright_{side}", 48, 1000), *STEEL), x=sx * 620, z=750))
        parts.append(s3d.at(s3d.material(s3d.cylinder("heart_bottom_bar", 48, 1240), *STEEL), x=-620, z=750, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("heart_top_bar", 48, 1240), *STEEL), x=-620, z=1702, ry=90))

    heart_pts = [
        (0, 750), (-300, 1000), (-620, 1250), (-620, 1450),
        (-420, 1650), (-180, 1650), (0, 1450), (180, 1650),
        (420, 1650), (620, 1450), (620, 1250), (300, 1000),
    ]
    heart = s3d.extrude("heart_backdrop_panel", s3d.poly(heart_pts), 24)
    parts.append(s3d.at(s3d.material(heart, *PINK), y=12, z=0, rx=90))

    roses = [
        (-520, 1280, PINK), (-380, 1450, RED), (-220, 1570, CREAM),
        (-60, 1480, PINK), (100, 1570, RED), (260, 1450, CREAM),
        (420, 1510, PINK), (540, 1300, RED), (-480, 1100, CREAM),
        (-300, 1180, PINK), (-120, 1260, RED), (80, 1220, CREAM),
        (280, 1160, PINK), (460, 1080, RED),
    ]
    with s3d.facets(6):
        for i, (x, z, mat) in enumerate(roses):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"fabric_rose_{i}", 110), *mat), x=x, y=-18, z=z - 55))

    return s3d.assembly("sd_flower_bouquet_stand_heart_shaped_floral_wall", *parts)
