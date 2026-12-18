"""Wasteland Pip-style rugged wrist-mounted dosimeter cuff seated at z=0."""
import sand3d as s3d

PLASTIC = ("plastic", "#4C583E")
FABRIC = ("fabric", "#524C3B")
SCREEN = ("light", "#44DD66")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Curved forearm shell seated at z=0 (110 x 95 x 44)
    shell = s3d.at(s3d.material(s3d.box("dosimeter_shell", 110, 95, 44), *PLASTIC), z=0)
    parts.append(shell)

    # Recessed phosphor screen on top
    screen = s3d.at(s3d.material(s3d.box("phosphor_screen", 56, 42, 12), *SCREEN), x=-12, z=42)
    parts.append(screen)

    # Side brass rotary dial (s3d.facets(12))
    with s3d.facets(12):
        dial = s3d.at(s3d.material(s3d.cylinder("rotary_dial", 28, 16), *BRASS), x=42, z=22, ry=90)
        parts.append(dial)

    # Fabric wrist straps
    for i, sx in enumerate((-42, 42)):
        strap = s3d.at(s3d.material(s3d.box(f"fabric_strap_{i}", 18, 104, 14), *FABRIC), x=sx, z=4)
        parts.append(strap)

    return s3d.assembly("geiger_wrist_pip_dosimeter", *parts)
