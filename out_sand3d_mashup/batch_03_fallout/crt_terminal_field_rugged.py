"""Military olive ruggedized field CRT diagnostic unit (560x500x680mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#4C583E")
TRIM = ("painted_metal", "#2D3326")
SCREEN = ("light", "#66FF77")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("chassis_base", 560, 500, 163), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("crt_housing", 515, 390, 517), *BODY), y=40, z=163))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel", 459, 28, 392), *DARK), y=-155, z=225))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 392, 14, 310), *SCREEN), y=-160, z=266))
    parts.append(s3d.at(s3d.material(s3d.box("crt_glass", 403, 8, 320), *GLASS), y=-165, z=261))
    parts.append(s3d.at(s3d.material(s3d.box("keyboard_deck", 492, 170, 32), *TRIM), y=-170, z=149, rx=10))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=201, y=120, z=660))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=201, y=120, z=870))
    return s3d.assembly("crt_terminal_field_rugged", *parts)
