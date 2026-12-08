"""Stylized low-poly bullseye lever dunk tank with trip-lever boom (2100x1650x2500 mm)."""
import sand3d as s3d

TANK = ("painted_metal", "#D4362C")
STEEL = ("steel", "#454B52")
WHITE = ("painted_metal", "#F2F2EE")
RED = ("painted_metal", "#D42626")
WATER = ("water", "#3E9BD4")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_base", 1500, 120), *STEEL), x=-200, z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("tank_wall", 1500, 1380, 1180), *TANK), x=-200, z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_water", 1360, 1020), *WATER), x=-200, z=140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("target_post", 90, 2380), *STEEL), x=650, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bullseye_white", 400, 40), *WHITE), x=650, y=-40, z=1900, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bullseye_red", 220, 56), *RED), x=650, y=-48, z=1990, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bullseye_dot", 80, 70), *RED), x=650, y=-56, z=2060, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("trip_boom", 1100, 70, 70), *STEEL), x=100, y=0, z=2430))
        parts.append(s3d.at(s3d.material(s3d.box("trip_pad", 260, 260, 40), *RED), x=-450, y=0, z=2460))
        parts.append(s3d.at(s3d.material(s3d.box("backstop_frame", 1200, 60, 1200), *STEEL), x=-200, y=780, z=1300))
    return s3d.assembly("ev_dunk_tank_bullseye_lever_tank", *parts)
