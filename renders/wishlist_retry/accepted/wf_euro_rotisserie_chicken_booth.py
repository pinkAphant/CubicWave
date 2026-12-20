"""Open-air Oktoberfest roast-chicken rotisserie kiosk with twin spits."""
import sand3d as s3d

PINE = ("pine", "#B88F58")
DARK_PINE = ("walnut", "#6E4A2B")
GLASS = ("glass", "#E2F4F8")
STEEL = ("brushed_steel", "#B8C0C8")
CHICKEN = ("oak", "#C98B42")
PRETZEL = ("oak", "#7A4A24")

WIDTH = 1650
DEPTH = 920
HEIGHT = 2350


def build():
    parts = []
    # Lower timber stall body (1650 x 820 x 920 at y=+50)
    counter = s3d.at(s3d.material(s3d.box("stall_counter_body", WIDTH, DEPTH - 100, 920), *PINE), y=50, z=0)
    counter_top = s3d.at(s3d.material(s3d.box("stall_countertop", WIDTH + 40, DEPTH, 48), *DARK_PINE), y=0, z=920)
    parts.extend([counter, counter_top])

    # Twin rotating spit rods + roast chickens on counter
    with s3d.facets(8):
        for idx, sx in enumerate((-420, 420)):
            spit_bar = s3d.at(s3d.material(s3d.cylinder(f"spit_rod_{idx}", 18, 560), *STEEL), x=sx, y=-180, z=968)
            chicken = s3d.at(s3d.material(s3d.sphere(f"roast_chicken_{idx}", 180), *CHICKEN), x=sx, y=-180, z=968)
            parts.extend([spit_bar, chicken])

    # Four corner timber posts (z=968..2120)
    for idx, (px, py) in enumerate(((-780, -360), (780, -360), (-780, 420), (780, 420))):
        post = s3d.at(s3d.material(s3d.box(f"stall_post_{idx}", 72, 72, 1152), *DARK_PINE), x=px, y=py, z=968)
        parts.append(post)

    # Front glass oven window pane
    front_glass = s3d.at(s3d.material(s3d.box("front_oven_glass", 1420, 16, 420), *GLASS), y=-380, z=968)
    parts.append(front_glass)

    # Pitched timber chalet roof (z=2120..2350)
    roof = s3d.at(s3d.material(s3d.wedge("chalet_roof", 1740, 980, 230, top=120), *DARK_PINE), z=2120)
    parts.append(roof)

    # Front pretzel signboard
    sign = s3d.at(s3d.material(s3d.box("pretzel_signboard", 680, 36, 220), *PRETZEL), y=-440, z=2080)
    parts.append(sign)

    return s3d.assembly("wf_euro_rotisserie_chicken_booth", *parts)
