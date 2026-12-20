"""Rust C12 industrial skin fridge seated at z=0: safety orange and dark slate armored
refrigerator with heavy latch handle, vents, and freezer door."""
import sand3d as s3d

ORANGE = ("painted_metal", "#f06418")
SLATE = ("painted_metal", "#2f353b")
STEEL = ("brushed_steel", "#a8abb0")


def build():
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.box("fridge_body", 750, 690, 1850), *ORANGE), z=0)
        door = s3d.at(s3d.material(s3d.box("main_door", 670, 40, 1150), *SLATE), y=-365, z=560)
        latch = s3d.at(s3d.material(s3d.box("latch_handle", 60, 60, 220), *STEEL), x=250, y=-405, z=1100)
        freezer = s3d.at(s3d.material(s3d.box("freezer_door", 670, 40, 420), *SLATE), y=-365, z=100)
        vent = s3d.at(s3d.material(s3d.box("vent_grille", 300, 30, 120), *SLATE), y=-365, z=1620)
        parts = [body, door, latch, freezer, vent]
        for i, z in enumerate((1650, 1690, 1730)):
            parts.append(s3d.at(s3d.material(s3d.box(f"vent_slat_{i}", 260, 12, 14), *STEEL), y=-382, z=z))
    return s3d.assembly("c12_ind_fridge", *parts)
