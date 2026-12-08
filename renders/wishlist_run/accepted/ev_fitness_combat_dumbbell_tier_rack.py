"""Stylized low-poly 2-tier combat dumbbell rack with 8 hexagonal pairs."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
HEX_DARK = ("steel", "#22262C")
CHROME = ("chrome", "#C8D0D8")


def build():
    parts = []
    # Two A-frame steel end supports (x = +/-885)
    for side, sx in [("left", -885), ("right", 885)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_foot_{side}", 80, 680, 40), *STEEL), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_f_{side}", 60, 60, 880), *STEEL), x=sx, y=-220, z=40))
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_b_{side}", 60, 60, 880), *STEEL), x=sx, y=220, z=40))

    # Two angled cradle shelves (z = 320 and z = 680)
    for tier, tz in enumerate((320, 680)):
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_shelf_{tier}", 1710, 220, 36), *STEEL), z=tz))
        parts.append(s3d.at(s3d.material(s3d.box(f"cradle_lip_{tier}", 1710, 24, 48), *STEEL), y=-110, z=tz + 36))

    # 8 pairs of faceted hexagonal dumbbells (4 per tier)
    with s3d.facets(6):
        for tier, tz in enumerate((356, 716)):
            for idx in range(4):
                dx = -600 + idx * 400
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hex_dumbbell_{tier}_{idx}", 140, 120), *HEX_DARK), x=dx - 150, y=0, z=tz + 70, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hex_dumbbell_{tier}_{idx}_b", 140, 120), *HEX_DARK), x=dx + 30, y=0, z=tz + 70, ry=90))
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"hex_grip_{tier}_{idx}", 36, 180), *CHROME), x=dx - 90, y=0, z=tz + 70, ry=90))

    return s3d.assembly("ev_fitness_combat_dumbbell_tier_rack", *parts)
