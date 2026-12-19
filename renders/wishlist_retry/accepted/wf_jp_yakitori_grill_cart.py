"""Japanese street yakitori charcoal skewer grill cart with glowing coals and lantern."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B8C0C8")
DARK_STEEL = ("steel", "#343A40")
COAL = ("light", "#FF551A")
LANTERN = ("light", "#FFE4B5")
WOOD = ("oak", "#8D623C")
RUBBER = ("rubber", "#1E2024")

WIDTH = 1350
DEPTH = 740
HEIGHT = 1950


def build():
    parts = []
    # Four rubber wheels at z=0..180
    with s3d.facets(8):
        for wx in (-560, 560):
            for wy in (-280, 280):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", 180, 48), *RUBBER),
                    x=wx,
                    y=wy,
                    z=90,
                    rx=90,
                )
                parts.append(wheel)

    # Brushed steel cart body (z=180..860)
    cart_body = s3d.at(
        s3d.material(s3d.box("cart_body", WIDTH, DEPTH, 680), *STEEL),
        z=180,
    )
    parts.append(cart_body)

    # Glowing binchotan coal bed recessed into top (z=860..880)
    coal_bed = s3d.at(
        s3d.material(s3d.box("binchotan_coals", 1180, 420, 24), *COAL),
        x=-40,
        y=-60,
        z=856,
    )
    parts.append(coal_bed)

    # Grill grate bars across coal bed (z=880..900)
    for i in range(6):
        bar = s3d.at(
            s3d.material(s3d.box(f"grate_bar_{i}", 1180, 16, 20), *DARK_STEEL),
            x=-40,
            y=-220 + i * 64,
            z=880,
        )
        parts.append(bar)

    # Skewer rack on side (z=900..1120)
    rack_post_l = s3d.at(
        s3d.material(s3d.box("skewer_rack_post_l", 32, 32, 240), *DARK_STEEL),
        x=-580,
        y=240,
        z=860,
    )
    rack_post_r = s3d.at(
        s3d.material(s3d.box("skewer_rack_post_r", 32, 32, 240), *DARK_STEEL),
        x=580,
        y=240,
        z=860,
    )
    rack_bar = s3d.at(
        s3d.material(s3d.box("skewer_rack_bar", 1200, 24, 24), *DARK_STEEL),
        y=240,
        z=1080,
    )
    parts.extend([rack_post_l, rack_post_r, rack_bar])

    # Overhead canopy posts (z=860..1840)
    for px in (-620, 620):
        for py in (-310, 310):
            post = s3d.at(
                s3d.material(s3d.box(f"canopy_post_{px}_{py}", 36, 36, 980), *DARK_STEEL),
                x=px,
                y=py,
                z=860,
            )
            parts.append(post)

    # Canopy roof (z=1840..1950)
    canopy = s3d.at(
        s3d.material(s3d.box("canopy_roof", WIDTH, DEPTH, 110), *WOOD),
        z=1840,
    )
    parts.append(canopy)

    # Hanging paper lantern under canopy front (z=1620..1840)
    with s3d.facets(8):
        lantern = s3d.at(
            s3d.material(s3d.cylinder("paper_lantern", 160, 220), *LANTERN),
            x=0,
            y=-280,
            z=1620,
        )
        parts.append(lantern)

    return s3d.assembly("wf_jp_yakitori_grill_cart", *parts)
