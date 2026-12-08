"""Saguaro cactus-shaped green sisal cat scratching post with flower bud."""
import sand3d as s3d

FABRIC_GREEN = ("fabric", "#2E8B4E")
FABRIC_BASE = ("fabric", "#B58352")
FLOWER_GOLD = ("glossy_plastic", "#FFCA3A")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_base", 340, 44), *FABRIC_BASE), z=0)
        trunk = s3d.at(s3d.material(s3d.cylinder("rope_trunk", 110, 560), *FABRIC_GREEN), z=44)
        bud = s3d.at(s3d.material(s3d.sphere("flower_bud", 56), *FLOWER_GOLD), z=624)
        parts.extend([base, trunk, bud])

        # Two curved arms reaching outward to 340 mm wide
        for side, sx in [("left", -1), ("right", 1)]:
            arm_low = s3d.at(
                s3d.material(s3d.cylinder(f"arm_low_{side}", 64, 110), *FABRIC_GREEN),
                x=sx * 40,
                z=260,
                ry=sx * 90,
            )
            arm_up = s3d.at(
                s3d.material(s3d.cylinder(f"arm_up_{side}", 64, 180), *FABRIC_GREEN),
                x=sx * 138,
                z=260,
            )
            parts.extend([arm_low, arm_up])

    return s3d.assembly("pet_cat_scratcher_cactus", *parts)
