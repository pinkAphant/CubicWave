"""Welded corrugated scrap-sheet sniper cover shield with viewing slot 1880x860x1520 mm."""
import sand3d as s3d

SHEET = ("painted_metal", "#58646C")
RUST = ("painted_metal", "#86462E")
FRAME = ("steel", "#3A3F45")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_skid_l", 120, 860, 80), *FRAME), x=-760, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("base_skid_r", 120, 860, 80), *FRAME), x=760, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_plate", 1880, 80, 960), *SHEET), y=-180, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("upper_plate", 1880, 80, 320), *RUST), y=-180, z=1200))
    parts.append(s3d.at(s3d.material(s3d.box("post_l", 100, 100, 1440), *FRAME), x=-760, y=-120, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("post_r", 100, 100, 1440), *FRAME), x=760, y=-120, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("brace_l", 80, 560, 80), *FRAME), x=-760, y=140, z=560, rx=38))
    parts.append(s3d.at(s3d.material(s3d.box("brace_r", 80, 560, 80), *FRAME), x=760, y=140, z=560, rx=38))
    return s3d.assembly("barricade_scrap_shield", *parts)
