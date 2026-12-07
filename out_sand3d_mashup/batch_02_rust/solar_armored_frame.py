"""Reinforced steel-cage armored solar panel with protective mesh bars 1600x1040x1280 mm."""
import sand3d as s3d

STEEL = ("steel", "#3C4147")
FRAME = ("painted_metal", "#525C64")
CELL = ("glass", "#1C345A")
BAR = ("brushed_steel", "#707880")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 110, 960, 70), *STEEL), x=-620, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 110, 960, 70), *STEEL), x=620, z=0))
    for sx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 64, 64, 420), *STEEL), x=sx, y=-380, z=70))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 64, 64, 880), *STEEL), x=sx, y=380, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("panel_frame", 1600, 1040, 58), *FRAME), z=710, rx=-26))
    parts.append(s3d.at(s3d.material(s3d.box("panel_cells", 1510, 950, 20), *CELL), z=760, rx=-26))
    for bx in range(-620, 700, 260):
        parts.append(s3d.at(s3d.material(s3d.box(f"cage_bar_{bx}", 28, 1000, 28), *BAR), x=bx, z=788, rx=-26))
    return s3d.assembly("solar_armored_frame", *parts)
