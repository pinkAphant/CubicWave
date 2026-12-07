"""Classic 90s aluminium & glass bus shelter with illuminated ad lightbox (3600x1540x2520mm)."""
import sand3d as s3d

FRAME = ("painted_metal", "#343A40")
ACC = ("painted_metal", "#1D4E89")
LIGHT = ("light", "#FFE45E")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#262A30")
BENCH = ("aluminium", "#B8C2CC")


def build():
    parts = []
    # Shelter structural columns, wind-screen glazing, bench, ad box, and roof
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_1", 90, 90, 2360), *FRAME), x=-1720, y=670))
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_2", 90, 90, 2360), *FRAME), y=670))
    parts.append(s3d.at(s3d.material(s3d.box("rear_col_3", 90, 90, 2360), *FRAME), x=1720, y=670))
    parts.append(s3d.at(s3d.material(s3d.box("front_col_4", 90, 90, 2360), *FRAME), x=-1720, y=-670))
    parts.append(s3d.at(s3d.material(s3d.box("front_col_5", 90, 90, 2360), *FRAME), x=1720, y=-670))
    parts.append(s3d.at(s3d.material(s3d.box("back_glass_6", 3360, 20, 1880), *GLASS), y=670, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("ad_frame_7", 140, 1320, 2060), *FRAME), x=1720, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("ad_glow_8", 156, 1160, 1720), *LIGHT), x=1720, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat_9", 2620, 420, 54), *BENCH), x=-280, y=370, z=440))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_10", 64, 340, 440), *STEEL), x=-1480, y=370))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_11", 64, 340, 440), *STEEL), x=920, y=370))
    parts.append(s3d.at(s3d.material(s3d.box("roof_12", 3760, 1660, 140), *ACC), z=2360))
    return s3d.assembly("bus_shelter_90s_adbox", *parts)
