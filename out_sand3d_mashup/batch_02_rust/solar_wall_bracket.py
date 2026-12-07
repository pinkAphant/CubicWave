"""Steep-angle winter solar panel on heavy upright steel wall stanchions 1520x780x1680 mm."""
import sand3d as s3d

STEEL = ("steel", "#3E444A")
FRAME = ("aluminium", "#A0A8B0")
CELL = ("glass", "#182E50")
BOX = ("plastic", "#24282C")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 110, 700, 70), *STEEL), x=-580, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 110, 700, 70), *STEEL), x=580, z=0))
    for sx in (-580, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 64, 64, 560), *STEEL), x=sx, y=-250, z=70))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 64, 64, 1380), *STEEL), x=sx, y=250, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("panel_frame", 1520, 780, 58), *FRAME), z=1030, rx=-42))
    parts.append(s3d.at(s3d.material(s3d.box("panel_cells", 1430, 690, 20), *CELL), z=1080, rx=-42))
    return s3d.assembly("solar_wall_bracket", *parts)
