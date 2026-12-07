"""Vault overseer dual-CRT wide security console (1180x640x1340mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#2F4868")
TRIM = ("painted_metal", "#C9A234")
SCREEN = ("light", "#55FF99")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("leg_l", 120, 550, 780), *DARK), x=-495, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("leg_r", 120, 550, 780), *DARK), x=495, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("desk_top", 1180, 640, 64), *TRIM), z=748))
    parts.append(s3d.at(s3d.material(s3d.box("console_back", 1132, 371, 560), *BODY), y=115, z=812))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel_1", 448, 28, 403), *DARK), x=-283, y=-76, z=864))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen_1", 377, 14, 313), *SCREEN), x=-283, y=-83, z=904))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel_2", 448, 28, 403), *DARK), x=283, y=-76, z=864))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen_2", 377, 14, 313), *SCREEN), x=283, y=-83, z=904))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-268, z=723))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=424, y=153, z=1320))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=424, y=153, z=1530))
    return s3d.assembly("crt_terminal_overseer_dual", *parts)
