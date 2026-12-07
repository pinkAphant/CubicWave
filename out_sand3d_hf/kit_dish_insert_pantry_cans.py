"""Open-air pre-arranged pantry shelf dry-goods cluster (520x260x300mm)."""
import sand3d as s3d

LINER = ("plastic", "#D8D4CA")
CEREAL_YELLOW = ("painted_metal", "#E6B83A")
CEREAL_STRIPE = ("painted_metal", "#C93D33")
GLASS = ("glass", "#D5ECEF")
WALNUT = ("walnut", "#5E3A20")
CAN_RED = ("painted_metal", "#C6382E")
CAN_GREEN = ("painted_metal", "#3E7A4B")
CAN_GOLD = ("painted_metal", "#D6A13B")
STEEL = ("brushed_steel", "#C4C9CE")


def build():
    liner = s3d.at(
        s3d.material(s3d.box("shelf_liner_mat", 520, 260, 10), *LINER),
        x=0,
        y=0,
        z=0,
    )

    # Left: tall yellow cereal box (200 x 72 x 296 mm seated at z=4 -> top z=300)
    cereal_box = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("cereal_box", 200, 72, 296), 2), *CEREAL_YELLOW),
        x=-158,
        y=-20,
        z=4,
    )
    cereal_band = s3d.at(
        s3d.material(s3d.box("cereal_label_band", 180, 10, 120), *CEREAL_STRIPE),
        x=-158,
        y=-53,
        z=120,
    )

    parts = [liner, cereal_box, cereal_band]
    with s3d.facets(8):
        # Center: two tall glass pasta and rice canisters with walnut stoppers
        pasta_jar = s3d.at(
            s3d.material(s3d.cylinder("pasta_canister_glass", 104, 226), *GLASS),
            x=4,
            y=55,
            z=4,
        )
        pasta_lid = s3d.at(
            s3d.material(s3d.cylinder("pasta_walnut_stopper", 92, 30), *WALNUT),
            x=4,
            y=55,
            z=230,
        )
        rice_jar = s3d.at(
            s3d.material(s3d.cylinder("rice_canister_glass", 100, 175), *GLASS),
            x=20,
            y=-65,
            z=4,
        )
        rice_lid = s3d.at(
            s3d.material(s3d.cylinder("rice_walnut_stopper", 88, 28), *WALNUT),
            x=20,
            y=-65,
            z=179,
        )
        parts.extend([pasta_jar, pasta_lid, rice_jar, rice_lid])

        # Right: 2-tier stack of 4 colorful soup cans (rims >=10mm thick)
        can_specs = [
            ("soup_can_red_fl", CAN_RED, 130, -60, 4),
            ("soup_can_green_rl", CAN_GREEN, 130, 50, 4),
            ("soup_can_gold_fr", CAN_GOLD, 210, -50, 4),
            ("soup_can_red_top", CAN_RED, 170, -5, 114),
        ]
        for name, mat, cx, cy, cz in can_specs:
            rim_b = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim_b", 84, 10), *STEEL), x=cx, y=cy, z=cz)
            body = s3d.at(s3d.material(s3d.cylinder(name, 82, 90), *mat), x=cx, y=cy, z=cz + 10)
            rim_t = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim_t", 84, 10), *STEEL), x=cx, y=cy, z=cz + 100)
            parts.extend([rim_b, body, rim_t])

    return s3d.assembly("kit_dish_insert_pantry_cans", *parts)
