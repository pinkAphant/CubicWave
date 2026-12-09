"""Volcanic obsidian and molten orange armored industrial refrigerator."""
import sand3d as s3d

OBSIDIAN = ("painted_metal", "#16161A")
MOLTEN = ("painted_metal", "#FF5A1F")
STEEL = ("brushed_steel", "#B8C0C8")
DARK = ("steel", "#22252A")


def build():
    parts = []
    # Main obsidian body (750 x 680 x 1850)
    parts.append(s3d.at(s3d.material(s3d.box("fridge_body", 750, 680, 1850), *OBSIDIAN), z=0))
    # Top and bottom molten orange trim bands
    parts.append(s3d.at(s3d.material(s3d.box("top_trim", 758, 688, 44), *MOLTEN), z=1806))
    parts.append(s3d.at(s3d.material(s3d.box("bottom_trim", 758, 688, 44), *MOLTEN), z=0))
    # Upper main door + lower freezer door
    parts.append(s3d.at(s3d.material(s3d.box("main_door", 710, 24, 1120), *OBSIDIAN), y=-346, z=620))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_door", 710, 24, 540), *OBSIDIAN), y=-346, z=60))
    # Heavy latch handle
    parts.append(s3d.at(s3d.material(s3d.box("latch_handle", 36, 40, 260), *STEEL), x=-290, y=-362, z=920))
    # Bottom vent grille
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 620, 16, 120), *DARK), y=-346, z=120))
    # Side molten orange accent stripe
    parts.append(s3d.at(s3d.material(s3d.box("side_stripe", 12, 560, 1600), *MOLTEN), x=372, z=120))
    return s3d.assembly("c12_obsidian_fridge", *parts)
