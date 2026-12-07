"""Curved-hood industrial mainframe CRT workstation (840x720x1560mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#6E6A5E")
TRIM = ("painted_metal", "#383631")
SCREEN = ("light", "#3EFF72")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("lower_cabinet", 840, 720, 842), *BODY), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 638, 18, 378), *DARK), y=-360, z=134))
    parts.append(s3d.at(s3d.material(s3d.box("upper_hood", 806, 619, 718), *BODY), y=30, z=842))
    parts.append(s3d.at(s3d.material(s3d.box("visor_lip", 806, 120, 36), *TRIM), y=-316, z=1524))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 571, 16, 387), *SCREEN), y=-288, z=1014))
    parts.append(s3d.at(s3d.material(s3d.box("control_ledge", 772, 160, 44), *TRIM), y=-374, z=832))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-302, z=842))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=302, y=172, z=1540))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=302, y=172, z=1750))
    return s3d.assembly("crt_terminal_mainframe_hood", *parts)
