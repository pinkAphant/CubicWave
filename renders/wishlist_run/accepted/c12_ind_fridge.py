"""Rust C12 industrial skin fridge seated at z=0: safety orange and dark slate armored refrigerator with heavy latch handle, vents, and freezer door."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("brushed_steel", "#AEB6BE")


def build():
    parts = []
    # Armored body with recessed front door bay
    body = s3d.box("fridge_body", 750, 750, 1850)
    body = s3d.cut(body, s3d.at(s3d.box("door_bay", 670, 60, 1770), y=-375, z=40))
    parts.append(s3d.material(body, *ORANGE))

    # Main door + freezer door proud of the body front
    door = s3d.at(s3d.box("main_door", 650, 40, 1180), y=-355, z=40)
    parts.append(s3d.material(door, *SLATE))
    freezer = s3d.at(s3d.box("freezer_door", 650, 40, 560), y=-355, z=1250)
    parts.append(s3d.material(freezer, *SLATE))

    # Heavy latch handle on the main door
    with s3d.facets(8):
        handle = s3d.at(s3d.cylinder("latch_handle", 40, 300), x=250, y=-395, z=700)
        parts.append(s3d.material(handle, *STEEL))

    # Vent slats on the lower front
    for i in range(4):
        slat = s3d.at(s3d.box(f"vent_slat_{i}", 500, 16, 30), y=-383, z=120 + i * 70)
        parts.append(s3d.material(slat, *SLATE))

    return s3d.assembly("c12_ind_fridge", *parts)
