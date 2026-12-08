"""Wasteland Pip-style rugged wrist dosimeter cuff seated at z=0 (110x95x75 mm)."""
import sand3d as s3d

OLIVE = ("plastic", "#4C583E")
FABRIC = ("fabric", "#524C3B")
SCREEN = ("light", "#44DD66")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Curved forearm shell (hollowed cuff) + fabric straps
    with s3d.facets(12):
        cuff = s3d.at(s3d.cylinder("forearm_shell", 92, 62), z=0)
        cuff = s3d.cut(cuff, s3d.at(s3d.cylinder("cuff_bore", 68, 62), z=0))
        parts.append(s3d.material(cuff, *OLIVE))
        for sy in (-32, 32):
            parts.append(s3d.material(
                s3d.at(s3d.box("fabric_strap", 18, 12, 26), x=42, y=sy, z=18), *FABRIC))
    # Recessed phosphor screen on top of the cuff
    parts.append(s3d.material(
        s3d.at(s3d.box("phosphor_screen", 44, 30, 10), x=0, y=0, z=62), *SCREEN))
    # Side rotary dial
    with s3d.facets(12):
        dial = s3d.at(s3d.cylinder("rotary_dial", 26, 18), x=42, z=31, ry=90)
        parts.append(s3d.material(dial, *BRASS))
    return s3d.assembly("geiger_wrist_pip_dosimeter", *parts)
