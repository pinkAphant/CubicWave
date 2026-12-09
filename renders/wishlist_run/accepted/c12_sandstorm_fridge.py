"""Rust C12 sandstorm skin fridge seated at z=0: desert tan (#c8b08a) and matte olive (#555d42) armored industrial refrigerator with heavy latch handle, vents, and freezer door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

W, D, H = 750, 750, 1850
TAN = ("painted_metal", "#c8b08a")
OLIVE = ("painted_metal", "#555d42")
STEEL = ("brushed_steel", "#a8abb0")
DARK = ("steel", "#2b2e33")


def build():
    parts = []
    # recessed toe plinth + main body
    parts.append(s3d.material(s3d.box("toe_plinth", 690, 690, 60), *DARK))
    parts.append(s3d.at(s3d.material(s3d.box("fridge_body", W, D, H - 60), *TAN), z=60))
    # olive armored front door with freezer split
    parts.append(s3d.at(s3d.material(s3d.box("main_door", 690, 40, 1180), *OLIVE), y=-(D / 2 + 20), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_door", 690, 40, 520), *OLIVE), y=-(D / 2 + 20), z=1290))
    # heavy latch handle + latch plate
    parts.append(s3d.at(s3d.material(s3d.box("latch_plate", 90, 20, 220), *STEEL), x=270, y=-(D / 2 + 45), z=1000))
    parts.append(s3d.at(s3d.material(s3d.box("latch_handle", 40, 40, 160), *DARK), x=270, y=-(D / 2 + 60), z=1030))
    # vent slots on lower door
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_{i}", 500, 16, 24), *DARK), y=-(D / 2 + 40), z=200 + i * 60))
    # top olive cap band
    parts.append(s3d.at(s3d.material(s3d.box("top_cap", W, D, 60), *OLIVE), z=H - 60))
    return s3d.assembly("c12_sandstorm_fridge", *parts)
