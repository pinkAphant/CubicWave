"""Light-gun rail shooter arcade cabinet with twin side holsters (780x880x1860mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#1F2A38")
ACCENT = ("painted_metal", "#FF2A54")
NEON = ("light", "#38B6FF")
BTN = ("glossy_plastic", "#FFB703")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Light-gun shooter cabinet with dual holsters and recoil guns
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_1", 780, 760, 860), *CAB), y=60))
    parts.append(s3d.at(s3d.material(s3d.box("upper_box_2", 780, 680, 760), *CAB), y=100, z=860))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen_3", 640, 30, 520), *SCREEN), y=-245, z=980, rx=10))
    parts.append(s3d.at(s3d.material(s3d.box("gun_shelf_4", 780, 280, 100), *ACCENT), y=-300, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("holster_5", 90, 120, 180), *STEEL), x=-210, y=-400, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("gun_body_6", 44, 220, 70), *BTN), x=-210, y=-340, z=920, rx=-15))
    parts.append(s3d.at(s3d.material(s3d.box("gun_grip_7", 40, 60, 110), *STEEL), x=-210, y=-390, z=840, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("holster_8", 90, 120, 180), *STEEL), x=210, y=-400, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("gun_body_9", 44, 220, 70), *BTN), x=210, y=-340, z=920, rx=-15))
    parts.append(s3d.at(s3d.material(s3d.box("gun_grip_10", 40, 60, 110), *STEEL), x=210, y=-390, z=840, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("top_marquee_11", 780, 320, 240), *ACCENT), y=-120, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow_12", 680, 24, 170), *NEON), y=-282, z=1655))
    return s3d.assembly("arcade_cabinet_lightgun", *parts)
