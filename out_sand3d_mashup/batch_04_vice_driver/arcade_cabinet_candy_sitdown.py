"""90s white-shell Japanese candy-cab sit-down arcade cabinet (720x820x1480mm)."""
import sand3d as s3d

CAB = ("glossy_plastic", "#EAECEF")
ACCENT = ("painted_metal", "#FF4B6E")
NEON = ("light", "#00C2FF")
BTN = ("glossy_plastic", "#FFD166")
SCREEN = ("glass", "#182A38")
STEEL = ("steel", "#23272E")
CHROME = ("chrome", "#CFD6DC")


def build():
    parts = []
    # Rounded white-shell candy cabinet with low sit-down control deck
    parts.append(s3d.at(s3d.material(s3d.box("lower_shell_1", 720, 740, 680), *CAB), y=40))
    parts.append(s3d.at(s3d.material(s3d.box("coin_panel_2", 240, 24, 320), *STEEL), y=-336, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_console_3", 720, 320, 110), *ACCENT), y=-250, z=660))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_4", 16, 56), *CHROME), x=-160, y=-280, z=770))
    parts.append(s3d.at(s3d.material(s3d.sphere("ball_5", 38), *BTN), x=-160, y=-280, z=815))
    parts.append(s3d.at(s3d.material(s3d.cylinder("stick_6", 16, 56), *CHROME), x=120, y=-280, z=770))
    parts.append(s3d.at(s3d.material(s3d.sphere("ball_7", 38), *BTN), x=120, y=-280, z=815))
    parts.append(s3d.at(s3d.material(s3d.box("monitor_housing_8", 680, 560, 620), *CAB), y=90, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("crt_glass_9", 560, 32, 440), *SCREEN), y=-192, z=820, rx=18))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_pod_10", 680, 260, 160), *ACCENT), y=-40, z=1340))
    parts.append(s3d.at(s3d.material(s3d.box("marquee_glow_11", 560, 22, 110), *NEON), y=-174, z=1365))
    return s3d.assembly("arcade_cabinet_candy_sitdown", *parts)
