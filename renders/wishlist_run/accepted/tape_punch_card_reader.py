"""Retro mainframe punch-card reader desk seated at z=0."""
import sand3d as s3d

STEEL = ("painted_metal", "#385A78")
BRUSHED = ("brushed_steel", "#969CA2")
AMBER = ("light", "#FFAA22")
DARK = ("painted_metal", "#22262C")


def build():
    parts = []
    # Four steel legs (880 x 640 x 740)
    for lx in (-400, 400):
        for ly in (-280, 280):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 48, 48, 740), *STEEL), x=lx, y=ly, z=0))

    # Main console body (z=740..920)
    parts.append(s3d.at(s3d.material(s3d.box("console_body", 880, 640, 180), *STEEL), z=740))
    # Angled brushed-steel card-feed hopper on top (z=920..1080)
    parts.append(s3d.at(s3d.material(s3d.box("card_hopper", 420, 360, 160), *BRUSHED), x=-140, y=60, z=920))
    # Output stacker tray on right
    parts.append(s3d.at(s3d.material(s3d.box("stacker_tray", 240, 420, 48), *BRUSHED), x=280, y=-40, z=920))
    # Amber status panel on front
    parts.append(s3d.at(s3d.material(s3d.box("status_panel", 320, 24, 96), *AMBER), x=-180, y=-324, z=780))
    # Dark card-feed slot
    parts.append(s3d.at(s3d.material(s3d.box("card_slot", 260, 24, 48), *DARK), x=220, y=-324, z=800))

    return s3d.assembly("tape_punch_card_reader", *parts)
