"""Rust C12 cyber skin tool cupboard seated at z=0: electric violet and chrome tall wooden tool cupboard with double doors, padlock latch, and blueprint cubby."""
import sand3d as s3d

VIOLET = ("painted_metal", "#7B2CBF")
CHROME = ("chrome", "#CFD4DA")
DARK = ("painted_metal", "#23252A")
PAPER = ("plastic", "#DCE4EC")


def build():
    parts = []
    # Plinth base
    parts.append(s3d.at(s3d.material(s3d.box("cupboard_plinth", 500, 800, 60), *DARK), z=0))
    # Hollowed cupboard carcass (open front -Y)
    outer = s3d.at(s3d.box("cupboard_carcass", 500, 800, 1390), z=60)
    cavity = s3d.at(s3d.box("cupboard_cavity", 420, 720, 1290), x=0, y=-40, z=110)
    parts.append(s3d.material(s3d.cut(outer, cavity), *VIOLET))
    # Interior shelf
    parts.append(s3d.at(s3d.material(s3d.box("cupboard_shelf", 420, 700, 24), *CHROME), z=700))
    # Twin doors with recessed panels
    for sx, tag in ((-1, "l"), (1, "r")):
        door = s3d.at(s3d.box(f"cupboard_door_{tag}", 236, 24, 1280), x=sx * 124, y=-388, z=70)
        panel = s3d.at(s3d.box(f"door_panel_{tag}", 170, 12, 900), x=sx * 124, y=-402, z=250)
        parts.append(s3d.material(door, *VIOLET))
        parts.append(s3d.material(panel, *CHROME))
    # Padlock latch bar across the doors
    parts.append(s3d.at(s3d.material(s3d.box("padlock_latch", 120, 30, 60), *DARK), y=-410, z=680))
    # Blueprint cubby: protruding paper sheets on the side
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"blueprint_sheet_{i}", 120, 160, 10), *PAPER),
                            x=260, y=-100 + i * 20, z=300 + i * 14, ry=-90))
    return s3d.assembly("c12_cyber_tool_cupboard", *parts)
