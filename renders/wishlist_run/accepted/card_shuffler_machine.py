"""Automatic two-deck card shuffler with side hoppers and walnut fascia."""
import sand3d as s3d

PLASTIC = ("plastic", "#24282E")
WALNUT = ("walnut", "#6E4A2E")
CARD = ("plastic", "#F4F2EC")


def build():
    parts = []
    # Main shuffler body (140 x 110 x 96)
    parts.append(s3d.at(s3d.material(s3d.box("shuffler_body", 140, 110, 96), *PLASTIC), z=0))
    # Walnut fascia trim on front
    parts.append(s3d.at(s3d.material(s3d.box("walnut_fascia", 124, 12, 48), *WALNUT), y=-56, z=24))
    # Side card hoppers (left & right)
    for sx in (-86, 86):
        parts.append(s3d.at(s3d.material(s3d.box(f"card_hopper_{sx}", 38, 96, 72), *PLASTIC), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"card_stack_{sx}", 28, 80, 24), *CARD), x=sx, z=72))
    # Top output card tray
    parts.append(s3d.at(s3d.material(s3d.box("output_tray", 110, 76, 12), *WALNUT), z=96))
    asm = s3d.assembly("card_shuffler_machine", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
