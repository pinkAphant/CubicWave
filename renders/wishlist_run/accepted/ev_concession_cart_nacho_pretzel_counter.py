"""Stylized low-poly nacho and pretzel stadium concession cart."""
import sand3d as s3d

RED = ("painted_metal", "#C83228")
CREAM = ("painted_metal", "#F2E8D0")
GLASS = ("glass", "#9EC4D8")
BRASS = ("brass", "#D8A84E")
STEEL = ("steel", "#3A4048")
RUBBER = ("rubber", "#22252A")
PRETZEL = ("oak", "#7A421E")
CHEESE = ("plastic", "#F2B732")


def build():
    parts = []
    with s3d.facets(12):
        for i, (wx, wy) in enumerate(((-760, -340), (760, -340), (-760, 340), (760, 340))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{i}", 220, 64), *RUBBER), x=wx, y=wy, z=110, rx=90))

    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 1850, 950, 780), *RED), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 1850, 950, 44), *CREAM), z=890))

    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cheese_pump", 140, 320), *BRASS), x=-680, y=180, z=934))
        parts.append(s3d.at(s3d.material(s3d.sphere("pretzel_display", 260), *PRETZEL), x=520, y=120, z=934))

    parts.append(s3d.at(s3d.material(s3d.box("chip_warmer", 620, 420, 320), *GLASS), x=-220, y=80, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("warmer_frame", 640, 440, 36), *STEEL), x=-220, y=80, z=1254))

    for i, px in enumerate((-820, 820)):
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_post_{i}", 44, 44, 620), *STEEL), x=px, y=340, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_roof", 1850, 950, 60), *CREAM), z=1554))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_sign", 1200, 36, 340), *RED), y=-450, z=1610))

    return s3d.assembly("ev_concession_cart_nacho_pretzel_counter", *parts)
