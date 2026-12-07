"""Elevated A-frame open timber lifeguard observation chair (1500x1600x2950mm)."""
import sand3d as s3d

PRI = ("pine", "#F4F6F8")
SEC = ("painted_metal", "#D62828")
TRIM = ("painted_metal", "#C68B59")
ACC = ("plastic", "#FFE45E")
WOOD = ("oak", "#8D623C")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Elevated A-frame open lifeguard observation chair with ladder and umbrella
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_1", 90, 90, 1780), *PRI), x=-540, y=-340, z=8, rx=10))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_2", 90, 90, 1780), *PRI), x=-540, y=340, z=8, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("brace_3", 70, 760, 70), *TRIM), x=-540, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("leg_f_4", 90, 90, 1780), *PRI), x=540, y=-340, z=8, rx=10))
    parts.append(s3d.at(s3d.material(s3d.box("leg_b_5", 90, 90, 1780), *PRI), x=540, y=340, z=8, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("brace_6", 70, 760, 70), *TRIM), x=540, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("footrest_7", 1200, 320, 50), *WOOD), y=-420, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("seat_deck_8", 1220, 760, 70), *PRI), z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("chair_back_9", 1140, 70, 620), *SEC), y=340, z=1790, rx=-12))
    parts.append(s3d.at(s3d.material(s3d.box("rung_10", 980, 48, 48), *TRIM), y=-460, z=280))
    parts.append(s3d.at(s3d.material(s3d.box("rung_11", 980, 48, 48), *TRIM), y=-425, z=600))
    parts.append(s3d.at(s3d.material(s3d.box("rung_12", 980, 48, 48), *TRIM), y=-390, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("rung_13", 980, 48, 48), *TRIM), y=-355, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("rung_14", 980, 48, 48), *TRIM), y=-320, z=1560))
    parts.append(s3d.at(s3d.material(s3d.cylinder("umb_pole_15", 48, 1200), *STEEL), x=480, y=280, z=1720))
    parts.append(s3d.at(s3d.material(s3d.cone("umbrella_16", 1480, 260, d2=120), *SEC), x=480, y=280, z=2720))
    return s3d.assembly("lifeguard_tower_aframe_chair", *parts)
