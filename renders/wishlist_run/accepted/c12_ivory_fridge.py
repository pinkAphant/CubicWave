"""Rust C12 ivory skin fridge seated at z=0: aged ivory and walnut armored industrial refrigerator with heavy latch handle, vents, and freezer door."""
import sand3d as s3d

IVORY = ("painted_metal", "#e8e0cf")
WALNUT = ("walnut", "#4e3222")
STEEL = ("brushed_steel", "#aeb5bc")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("plinth", 750, 750, 60), *WALNUT))
    parts.append(s3d.at(s3d.material(s3d.box("body", 750, 750, 1790), *IVORY), z=60))
    # recessed walnut door panel on front (-Y)
    parts.append(s3d.at(s3d.material(s3d.box("door_panel", 650, 20, 1100), *WALNUT), y=-375, z=120))
    # heavy latch handle
    parts.append(s3d.at(s3d.material(s3d.box("latch_handle", 40, 40, 300), *STEEL), x=250, y=-395, z=900))
    # vent slats on the back (+Y)
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}", 500, 20, 30), *WALNUT), y=375, z=300 + i * 90))
    # freezer door seam band
    parts.append(s3d.at(s3d.material(s3d.box("freezer_seam", 690, 20, 30), *WALNUT), y=-375, z=1300))
    return s3d.assembly("c12_ivory_fridge", *parts)
