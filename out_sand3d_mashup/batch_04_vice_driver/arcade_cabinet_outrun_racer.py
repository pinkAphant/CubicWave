"""Sit-down 80s OutRun-style racing pod with wheel and bucket seat (860x1540x1680mm)."""
import sand3d as s3d

CAB = ("painted_metal", "#D62828")
ACCENT = ("painted_metal", "#FFCA3A")
NEON = ("light", "#22E8E8")
BTN = ("glossy_plastic", "#F4F6F8")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Sit-down OutRun racing pod with floor pan, bucket seat, pedals, and wheel
    parts.append(s3d.material(s3d.box("floor_pan_1", 860, 1520, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("front_cowling_2", 820, 620, 860), *CAB), y=-440, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("monitor_hood_3", 760, 520, 640), *CAB), y=-480, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("crt_glass_4", 640, 28, 460), *SCREEN), y=-220, z=1020, rx=-10))
    parts.append(s3d.at(s3d.material(s3d.box("dash_5", 760, 240, 160), *ACCENT), y=-180, z=760))
    parts.append(s3d.at(s3d.material(s3d.cylinder("steer_col_6", 48, 200), *CHROME), y=-80, z=840, rx=70))
    parts.append(s3d.at(s3d.material(s3d.torus("steer_wheel_7", 260, 30), *STEEL), y=30, z=870, rx=70))
    parts.append(s3d.at(s3d.material(s3d.box("pedal_8", 80, 140, 24), *CHROME), x=-120, y=-240, z=120, rx=35))
    parts.append(s3d.at(s3d.material(s3d.box("pedal_9", 80, 140, 24), *CHROME), x=80, y=-240, z=120, rx=35))
    parts.append(s3d.at(s3d.material(s3d.box("seat_base_10", 520, 480, 280), *STEEL), y=440, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("seat_cushion_11", 540, 480, 90), *CAB), y=440, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("seat_back_12", 520, 100, 660), *CAB), y=640, z=440, rx=-14))
    parts.append(s3d.at(s3d.material(s3d.box("top_header_13", 820, 240, 200), *NEON), y=-480, z=1480))
    return s3d.assembly("arcade_cabinet_outrun_racer", *parts)
