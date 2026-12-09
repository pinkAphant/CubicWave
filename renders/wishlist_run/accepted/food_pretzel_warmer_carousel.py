"""Rotating glass-door countertop soft pretzel warmer merchandiser."""
import sand3d as s3d

CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#E6F4FA")
OAK = ("oak", "#B5733A")


def build():
    parts = []
    # Chrome base plinth (360 x 360 x 40)
    parts.append(s3d.at(s3d.material(s3d.box("warmer_base", 360, 360, 40), *CHROME), z=0))
    # 4 corner chrome posts (z=40..440)
    for i, (px, py) in enumerate(((-168, -168), (168, -168), (-168, 168), (168, 168))):
        parts.append(s3d.at(s3d.material(s3d.box(f"warmer_post_{i}", 24, 24, 400), *CHROME), x=px, y=py, z=40))
    # 4 glass side panels (inset 2 mm from post centers)
    parts.append(s3d.at(s3d.material(s3d.box("warmer_glass_front", 312, 10, 380), *GLASS), y=-168, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("warmer_glass_back", 312, 10, 380), *GLASS), y=168, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("warmer_glass_left", 10, 312, 380), *GLASS), x=-168, z=50))
    parts.append(s3d.at(s3d.material(s3d.box("warmer_glass_right", 10, 312, 380), *GLASS), x=168, z=50))
    # Chrome top cap (z=440..480)
    parts.append(s3d.at(s3d.material(s3d.box("warmer_top_cap", 360, 360, 40), *CHROME), z=440))
    # Central chrome spindle + 3-tier prong tree
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("warmer_spindle", 24, 380), *CHROME), z=40))
        for t_i, tz in enumerate((120, 220, 320)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"warmer_tier_{t_i}", 220, 12), *CHROME), z=tz))
            for p_i, (px, py) in enumerate(((-70, 0), (70, 0), (0, -70), (0, 70))):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"warmer_prong_{t_i}_{p_i}", 10, 48), *CHROME), x=px, y=py, z=tz + 12))
    # 6 oak salted pretzels resting on tiers
    with s3d.facets(6):
        for i, (px, py, pz) in enumerate(((-70, 0, 132), (70, 0, 132), (0, -70, 132), (0, 70, 132), (-70, 0, 232), (70, 0, 232))):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"pretzel_{i}", 48), *OAK), x=px, y=py, z=pz))
    return s3d.assembly("food_pretzel_warmer_carousel", *parts)
