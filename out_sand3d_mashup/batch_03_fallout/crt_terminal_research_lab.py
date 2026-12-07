"""White-enamel laboratory twin-gauge CRT research terminal (740x600x1360mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#D4D2C8")
TRIM = ("painted_metal", "#3F5D6B")
SCREEN = ("light", "#52E8FF")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("lower_cabinet", 740, 600, 734), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 562, 18, 330), *DARK), y=-300, z=117))
    parts.append(s3d.at(s3d.material(s3d.box("upper_hood", 710, 516, 626), *BODY), y=30, z=734))
    parts.append(s3d.at(s3d.material(s3d.box("visor_lip", 710, 120, 36), *TRIM), y=-264, z=1324))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 503, 16, 338), *SCREEN), y=-240, z=884))
    parts.append(s3d.at(s3d.material(s3d.box("control_ledge", 680, 160, 44), *TRIM), y=-312, z=724))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-252, z=734))
    return s3d.assembly("crt_terminal_research_lab", *parts)
