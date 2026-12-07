"""Slanted Pip-Boy calibration and diagnostics terminal (600x560x1180mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4E5F52")
TRIM = ("painted_metal", "#B88C32")
SCREEN = ("light", "#44FF80")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("skid_l", 64, 560, 48), *DARK), x=-252, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("skid_r", 64, 560, 48), *DARK), x=252, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_body", 516, 414, 612), *BODY), z=48))
    parts.append(s3d.at(s3d.material(s3d.wedge("slanted_head", 600, 492, 520, top=235), *BODY), z=660))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 396, 16, 280), *SCREEN), y=-201, z=795, rx=-14))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-235, z=637))
    return s3d.assembly("crt_terminal_pip_diagnostic", *parts)
