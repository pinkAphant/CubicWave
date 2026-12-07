"""Heavy bolted bunker floor-to-wall CRT security kiosk (640x460x1520mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#5B5449")
TRIM = ("painted_metal", "#7C3B2B")
SCREEN = ("light", "#FF9D2E")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_plinth", 640, 460, 70), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 486, 303, 811), *BODY), y=20, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("trim_collar", 550, 340, 44), *TRIM), y=10, z=859))
    parts.append(s3d.at(s3d.material(s3d.box("terminal_head", 601, 377, 639), *BODY), y=15, z=881))
    parts.append(s3d.at(s3d.material(s3d.box("crt_recess", 499, 26, 396), *DARK), y=-179, z=1034))
    parts.append(s3d.at(s3d.material(s3d.box("crt_phosphor", 422, 14, 306), *SCREEN), y=-184, z=1079))
    parts.append(s3d.at(s3d.material(s3d.box("desk_shelf", 601, 180, 48), *TRIM), y=-211, z=865, rx=8))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=230, y=110, z=1500))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=230, y=110, z=1710))
    return s3d.assembly("crt_terminal_bunker_wall", *parts)
