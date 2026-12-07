"""RobCo desktop green-phosphor CRT terminal (520x480x560mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5E6B58")
TRIM = ("painted_metal", "#2B3229")
SCREEN = ("light", "#39FF6B")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chassis_base", 520, 480, 134), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crt_housing", 478, 374, 426), *BODY), y=38, z=134))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel", 426, 28, 323), *DARK), y=-148, z=185))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 364, 14, 255), *SCREEN), y=-153, z=219))
    parts.append(s3d.at(s3d.material(s3d.box("crt_glass", 374, 8, 264), *GLASS), y=-158, z=214))
    parts.append(s3d.at(s3d.material(s3d.box("keyboard_deck", 457, 163, 32), *TRIM), y=-163, z=120, rx=10))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-201, z=134))
    return s3d.assembly("crt_terminal_robco_desk", *parts)
