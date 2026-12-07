"""Low-profile roof-rack flat solar panel array on twin ballast rails 1720x1180x420 mm."""
import sand3d as s3d

BASE = ("concrete", "#76787A")
FRAME = ("aluminium", "#9EA6AE")
CELL = ("glass", "#1E3860")
STEEL = ("steel", "#3E4348")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("ballast_f", 1560, 160, 120), *BASE), y=-430, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ballast_b", 1560, 160, 120), *BASE), y=430, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("strut_b", 1500, 60, 180), *STEEL), y=430, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("panel_frame", 1720, 1180, 64), *FRAME), z=220, rx=-12))
    parts.append(s3d.at(s3d.material(s3d.box("cell_surface", 1640, 1100, 20), *CELL), z=276, rx=-12))
    return s3d.assembly("solar_roof_rack", *parts)
