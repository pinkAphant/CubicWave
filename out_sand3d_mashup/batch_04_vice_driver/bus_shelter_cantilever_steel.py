"""Cantilevered steel-ribbed expressway commuter bus stop (3400x1480x2480mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#2B303A")
ACC = ("painted_metal", "#E63946")
LIGHT = ("light", "#FFD166")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#262A30")
BENCH = ("aluminium", "#B8C2CC")


def build():
    parts = []
    # Shelter structural columns, wind-screen glazing, bench, ad box, and roof
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_1", 90, 90, 2360), *FRAME), x=-1720, y=670))
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_2", 90, 90, 2360), *FRAME), y=670))
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_3", 90, 90, 2360), *FRAME), x=1720, y=670))
    parts.append(s3d.at(s3d.material(s3d.box("back_glass_4", 3360, 20, 1880), *GLASS), y=670, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("ad_frame_5", 140, 1320, 2060), *FRAME), x=1720, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("ad_glow_6", 156, 1160, 1720), *LIGHT), x=1720, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat_7", 2620, 420, 54), *BENCH), x=-280, y=370, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_8", 64, 340, 440), *STEEL), x=-1480, y=370))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_9", 64, 340, 440), *STEEL), x=920, y=370))
    parts.append(s3d.at(s3d.material(s3d.box("roof_10", 3760, 1660, 140), *ACC), z=2360, rx=-5))
    return s3d.assembly("bus_shelter_cantilever_steel", *parts)
