"""Enclave armored black-steel amber-CRT command terminal (680x580x1480mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#23262B")
TRIM = ("painted_metal", "#4E555E")
SCREEN = ("light", "#FFB336")
GLASS = ("glass", "#D8F0E2")
DARK = ("steel", "#222528")
CHROME = ("chrome", "#C6CED4")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("foot_plinth", 680, 580, 70), *DARK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal_column", 516, 382, 788), *BODY), y=20, z=70))
    parts.append(s3d.at(s3d.material(s3d.box("trim_collar", 584, 429, 44), *TRIM), y=10, z=836))
    parts.append(s3d.at(s3d.material(s3d.box("terminal_head", 639, 475, 622), *BODY), y=15, z=858))
    parts.append(s3d.at(s3d.material(s3d.box("crt_recess", 530, 26, 385), *DARK), y=-226, z=1007))
    parts.append(s3d.at(s3d.material(s3d.box("crt_phosphor", 448, 14, 298), *SCREEN), y=-232, z=1050))
    parts.append(s3d.at(s3d.material(s3d.box("desk_shelf", 639, 180, 48), *TRIM), y=-266, z=842, rx=8))
    for kx in (-120, -40, 40, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"key_bank_{kx}", 62, 48, 18), *DARK), x=kx, y=-243, z=799))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("comms_mast", 18, 220), *CHROME), x=244, y=139, z=1460))
        parts.append(s3d.at(s3d.material(s3d.sphere("mast_tip", 34), *SCREEN), x=244, y=139, z=1670))
    return s3d.assembly("crt_terminal_enclave_amber", *parts)
