"""Three-step tiered glass backlit liquor bottle display riser with underglow."""
import sand3d as s3d

GLASS = ("glass", "#d4eef4")
NEON = ("light", "#ff44cc")
BOTTLE_A = ("glass", "#2e7d32")
BOTTLE_B = ("glass", "#8e24aa")
BOTTLE_C = ("glass", "#f57c00")


def build():
    parts = []
    # Three stepped glass tiers (1400 x 360 x 420)
    parts.append(s3d.at(s3d.material(s3d.box("tier_1", 1400, 360, 40), *GLASS), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("tier_2", 1400, 240, 40), *GLASS), y=60, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("tier_3", 1400, 140, 40), *GLASS), y=110, z=80))
    # Neon magenta underglow strip along front edge
    parts.append(s3d.at(s3d.material(s3d.box("neon_underglow", 1360, 16, 16), *NEON), y=-172, z=12))
    # Six liquor bottles across tiers
    with s3d.facets(8):
        for i, (bx, by, bz, mat) in enumerate([
            (-520, -80, 40, BOTTLE_A),
            (-300, -80, 40, BOTTLE_B),
            (-80, -80, 40, BOTTLE_C),
            (140, 20, 80, BOTTLE_A),
            (360, 20, 80, BOTTLE_B),
            (560, 20, 80, BOTTLE_C),
        ]):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"bottle_{i}", 72, 220), *mat), x=bx, y=by, z=bz))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"neck_{i}", 28, 60), *mat), x=bx, y=by, z=bz + 220))
    return s3d.assembly("backbar_liquor_display_led", *parts)
