"""Solar panel integrated with twin large rechargeable battery bank 1620x1060x1520 mm."""
import sand3d as s3d

STEEL = ("steel", "#40464C")
FRAME = ("aluminium", "#A2AAB2")
CELL = ("glass", "#1D365E")
BATT = ("painted_metal", "#3D5844")
TERM = ("copper", "#BC7844")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 110, 980, 70), *STEEL), x=-630, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 110, 980, 70), *STEEL), x=630, z=0))
    for sx in (-630, 630):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 64, 64, 420), *STEEL), x=sx, y=-390, z=70))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 64, 64, 880), *STEEL), x=sx, y=390, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("panel_frame", 1620, 1060, 58), *FRAME), z=710, rx=-26))
    parts.append(s3d.at(s3d.material(s3d.box("panel_cells", 1530, 970, 20), *CELL), z=760, rx=-26))
    for sx in (-260, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"battery_{sx}", 420, 320, 440), *BATT), x=sx, y=80, z=70))
        parts.append(s3d.at(s3d.material(s3d.box(f"term_{sx}", 60, 60, 50), *TERM), x=sx, y=80, z=510))
    return s3d.assembly("solar_battery_rig", *parts)
