"""Classic Rust single tilted photovoltaic solar panel on A-frame steel legs 1480x960x1180 mm."""
import sand3d as s3d

FRAME = ("aluminium", "#A2AAB2")
CELL = ("glass", "#1D355C")
STEEL = ("steel", "#40454B")
GRID = ("chrome", "#B8C0C8")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_l", 110, 880, 70), *STEEL), x=-560, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("foot_r", 110, 880, 70), *STEEL), x=560, z=0))
    for sx in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 64, 64, 420), *STEEL), x=sx, y=-340, z=70))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 64, 64, 880), *STEEL), x=sx, y=340, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("panel_frame", 1480, 960, 58), *FRAME), z=710, rx=-26))
    parts.append(s3d.at(s3d.material(s3d.box("panel_cells", 1390, 870, 20), *CELL), z=760, rx=-26))
    return s3d.assembly("solar_single_tilt", *parts)
