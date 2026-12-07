"""Narrow downtown sidewalk leaning-rail micro bus shelter (2400x1040x2420mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#3A4454")
ACC = ("painted_metal", "#F4B400")
LIGHT = ("light", "#EAECEF")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#262A30")
BENCH = ("aluminium", "#B8C2CC")


def build():
    parts = []
    # Shelter structural columns, wind-screen glazing, bench, ad box, and roof
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_1", 90, 90, 2360), *FRAME), x=-1120, y=440))
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_2", 90, 90, 2360), *FRAME), x=1120, y=440))
    parts.append(s3d.at(s3d.material(s3d.box("front_col_3", 90, 90, 2360), *FRAME), x=-1120, y=-440))
    parts.append(s3d.at(s3d.material(s3d.box("front_col_4", 90, 90, 2360), *FRAME), x=1120, y=-440))
    parts.append(s3d.at(s3d.material(s3d.box("back_glass_5", 2160, 20, 1880), *GLASS), y=440, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("lean_rail_6", 2080, 90, 90), *ACC), y=260, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("roof_7", 2560, 1200, 140), *ACC), z=2360))
    return s3d.assembly("bus_shelter_micro_lean", *parts)
