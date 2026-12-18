"""Vice City C12 electric teal and chrome double glass lobby door."""
import sand3d as s3d

TEAL = ("painted_metal", "#00A896")
CHROME = ("chrome", "#D0D6DC")
GLASS = ("glass", "#88E8FF")
STEEL = ("brushed_steel", "#A6B2BC")


def build():
    parts = []
    # Flanking curved glass-block sidelights (350 mm wide)
    for side, sx in [("left", -575), ("right", 575)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"sidelight_base_{side}", 350, 120, 120), *TEAL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"sidelight_glass_{side}", 310, 80, 1910), *GLASS), x=sx, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"sidelight_cap_{side}", 350, 120, 120), *CHROME), x=sx, z=2030))

    # Central double glass door (800 mm wide)
    parts.append(s3d.at(s3d.material(s3d.box("door_threshold", 800, 150, 40), *CHROME), x=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 380, 60, 1990), *GLASS), x=-196, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 380, 60, 1990), *GLASS), x=196, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("door_mullion", 40, 80, 1990), *CHROME), x=0, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("door_transom", 800, 120, 120), *TEAL), x=0, z=2030))

    return s3d.assembly("vice_teal_glass_block_door", *parts)
