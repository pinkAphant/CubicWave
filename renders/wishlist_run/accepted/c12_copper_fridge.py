"""Rust C12 copper skin fridge seated at z=0: oxidized copper (#3a8e7e) and hammered bronze (#b87333) armored industrial refrigerator with heavy latch handle, vents, and freezer door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#b87333")
OXIDE = ("painted_metal", "#3a8e7e")
DARK = ("steel", "#2b2e33")
CHROME = ("chrome", "#d4d9df")


def build():
    parts = []
    # Main body (750 x 680 x 1850)
    body = s3d.at(s3d.material(s3d.box("fridge_body", 750, 680, 1850), *COPPER), z=0)
    parts.append(body)

    # Front door (inset 20mm from front face)
    door = s3d.at(s3d.material(s3d.box("fridge_door", 690, 24, 1780), *OXIDE), y=-342, z=35)
    parts.append(door)

    # Freezer door seam line
    seam = s3d.at(s3d.material(s3d.box("freezer_seam", 690, 8, 12), *DARK), y=-352, z=1320)
    parts.append(seam)

    # Heavy latch handle
    handle = s3d.at(s3d.material(s3d.box("latch_handle", 36, 40, 220), *CHROME), x=-270, y=-365, z=920)
    parts.append(handle)

    # Bottom vent grille
    vent = s3d.at(s3d.material(s3d.box("vent_grille", 520, 16, 120), *DARK), y=-346, z=80)
    parts.append(vent)

    return s3d.assembly("c12_copper_fridge", *parts)
