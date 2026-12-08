"""Stylized low-poly 2-tier brass and glass rolling VIP bottle service cart."""
import sand3d as s3d

BRASS = ("brass", "#D4A83A")
GLASS = ("glass", "#9EC4D8")
STEEL = ("steel", "#D0D6DE")
RUBBER = ("rubber", "#22252A")
CHAMPAGNE = ("light", "#FFE28A")


def build():
    parts = []
    # 4 caster wheels at z=0..60 (rx=90 centers Z at z_arg)
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-420, -210), (420, -210), (-420, 210), (420, 210))):
            wheel = s3d.at(s3d.material(s3d.cylinder(f"cart_caster_{i}", 60, 32), *RUBBER), x=wx, y=wy, z=30, rx=90)
            parts.append(wheel)

    # 4 brass corner posts (z=60..940)
    for i, (px, py) in enumerate(((-440, -230), (440, -230), (-440, 230), (440, 230))):
        post = s3d.at(s3d.material(s3d.box(f"cart_post_{i}", 24, 24, 880), *BRASS), x=px, y=py, z=60)
        parts.append(post)

    # Lower brass shelf (z=120..144)
    lower_shelf = s3d.at(s3d.material(s3d.box("cart_lower_shelf", 904, 484, 24), *BRASS), z=120)
    # Upper glass shelf (z=520..540)
    upper_shelf = s3d.at(s3d.material(s3d.box("cart_upper_shelf", 904, 484, 20), *GLASS), z=520)
    # Top brass rail frame (z=920..940)
    top_rail = s3d.at(s3d.material(s3d.box("cart_top_rail", 904, 484, 20), *BRASS), z=920)
    parts.extend([lower_shelf, upper_shelf, top_rail])

    # Illuminated steel champagne bucket on lower shelf (z=144..320)
    with s3d.facets(12):
        bucket = s3d.at(s3d.material(s3d.cylinder("champagne_bucket", 220, 176), *STEEL), x=-220, z=144)
        bucket_glow = s3d.at(s3d.material(s3d.cylinder("champagne_glow", 190, 24), *CHAMPAGNE), x=-220, z=300)
        parts.extend([bucket, bucket_glow])

        # 4 champagne flutes on upper shelf (z=540..740)
        for i, fx in enumerate((120, 220, 320, 420)):
            flute = s3d.at(s3d.material(s3d.cylinder(f"champagne_flute_{i}", 56, 200), *GLASS), x=fx, y=0, z=540)
            parts.append(flute)

    return s3d.assembly("ev_vip_lounge_bottle_service_cart", *parts)
