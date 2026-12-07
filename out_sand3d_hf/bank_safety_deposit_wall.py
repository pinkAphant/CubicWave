"""Bank vault modular safety-deposit lockbox wall nest (1200x580x2000mm)."""
import sand3d as s3d

MATTE_STEEL = ("painted_metal", "#343840")
BRUSHED = ("brushed_steel", "#C4CCD2")
BRASS = ("brass", "#D4A446")
TIN_BLACK = ("painted_metal", "#1D2024")


def build():
    # Outer cabinet walls (564 deep at y=+8 so front locks reach y=-290 -> 580mm total depth)
    base = s3d.at(s3d.material(s3d.box("vault_base", 1200, 564, 600), *MATTE_STEEL), x=0, y=8, z=0)
    mid = s3d.at(s3d.material(s3d.box("vault_mid_divider", 1200, 564, 300), *MATTE_STEEL), x=0, y=8, z=900)
    top = s3d.at(s3d.material(s3d.box("vault_top", 1200, 564, 500), *MATTE_STEEL), x=0, y=8, z=1500)

    parts = [base, mid, top]
    for z0 in [600, 1200]:
        parts.append(s3d.at(s3d.material(s3d.box(f"wall_l_{z0}", 350, 564, 300), *MATTE_STEEL), x=-425, y=8, z=z0))
        parts.append(s3d.at(s3d.material(s3d.box(f"wall_r_{z0}", 350, 564, 300), *MATTE_STEEL), x=425, y=8, z=z0))
        parts.append(s3d.at(s3d.material(s3d.box(f"wall_b_{z0}", 500, 120, 300), *MATTE_STEEL), x=0, y=230, z=z0))
        parts.append(s3d.at(s3d.material(s3d.box(f"bond_tin_{z0}", 420, 380, 180), *TIN_BLACK), x=0, y=-6, z=z0 + 10))

    # Grid of brushed_steel and brass lockbox faceplates on front (top <= 1980)
    for rz in [150, 420, 1050, 1620, 1810]:
        for cx in [-400, 0, 400]:
            parts.append(s3d.at(s3d.material(s3d.box(f"plate_{cx}_{rz}", 340, 12, 160), *BRUSHED), x=cx, y=-276, z=rz))
            parts.append(s3d.at(s3d.material(s3d.box(f"lock_{cx}_{rz}", 30, 10, 30), *BRASS), x=cx + 110, y=-285, z=rz + 60))

    # Two hinged steel box doors
    door_lo = s3d.at(s3d.material(s3d.box("box_door_lower_panel", 496, 22, 296), *BRUSHED), x=0, y=-272, z=602)
    lock_lo = s3d.at(s3d.material(s3d.box("box_door_lower_lock", 36, 16, 40), *BRASS), x=-180, y=-282, z=730)
    door_lo_grp = s3d.group("box_door_lower_group", door_lo, lock_lo)
    s3d.joint("box_door_lower", door_lo_grp, on=s3d.bbox(parts[4], "-X-Y-Z"), kind="revolute", axis="-Z", range=(0, 110))

    door_hi = s3d.at(s3d.material(s3d.box("box_door_upper_panel", 496, 22, 296), *BRUSHED), x=0, y=-272, z=1202)
    lock_hi = s3d.at(s3d.material(s3d.box("box_door_upper_lock", 36, 16, 40), *BRASS), x=-180, y=-282, z=1330)
    door_hi_grp = s3d.group("box_door_upper_group", door_hi, lock_hi)
    s3d.joint("box_door_upper", door_hi_grp, on=s3d.bbox(parts[8], "-X-Y-Z"), kind="revolute", axis="-Z", range=(0, 110))

    return s3d.assembly("bank_safety_deposit_wall", *parts, door_lo_grp, door_hi_grp)
