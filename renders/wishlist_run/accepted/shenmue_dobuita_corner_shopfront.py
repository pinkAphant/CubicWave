"""Weathered cedar and slate corner shopfront with glazed display window."""
import sand3d as s3d

CEDAR = ("oak", "#6E472B")
SLATE = ("concrete", "#3B424C")
GLASS = ("glass", "#86B8C8")
CANOPY_A = ("fabric", "#B83B2E")
CANOPY_B = ("fabric", "#E8E2D0")
STEEL = ("brushed_steel", "#AEB5BC")


def build():
    parts = []
    # Main shopfront wall (2200 x 200 x 2400) at y=+1000
    parts.append(s3d.at(s3d.material(s3d.box("shop_main_wall", 2200, 200, 2400), *CEDAR), y=1000, z=0))
    # Side return wall (200 x 2000 x 2400) at x=-500
    parts.append(s3d.at(s3d.material(s3d.box("shop_side_wall", 200, 2000, 2400), *CEDAR), x=-500, y=-100, z=0))
    # Slate roof cap
    parts.append(s3d.at(s3d.material(s3d.box("slate_roof_cap", 2200, 2200, 120), *SLATE), y=0, z=2280))

    # Striped canopy awning projecting toward -Y
    for i in range(6):
        mat = CANOPY_A if i % 2 == 0 else CANOPY_B
        stripe = s3d.material(s3d.box(f"canopy_stripe_{i}", 340, 420, 48), *mat)
        parts.append(s3d.at(stripe, x=-850 + i * 340, y=-920, z=2080))

    # Glazed display window on main wall
    parts.append(s3d.at(s3d.material(s3d.box("display_glass", 1200, 24, 1100), *GLASS), x=200, y=890, z=700))
    parts.append(s3d.at(s3d.material(s3d.box("display_mullion", 40, 40, 1100), *STEEL), x=200, y=880, z=700))

    # Side door on -X wall
    parts.append(s3d.at(s3d.material(s3d.box("side_door", 24, 760, 1900), *CEDAR), x=-608, y=-200, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 30, 30, 140), *STEEL), x=-620, y=-480, z=960))

    return s3d.assembly("shenmue_dobuita_corner_shopfront", *parts)
