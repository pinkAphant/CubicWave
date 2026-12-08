"""Tabletop striped-canopy ice-cream parlor stand with 4 gelato tubs."""
import sand3d as s3d

PINK = ("painted_metal", "#f472b6")
CREAM = ("velvet", "#faf7f2")
STEEL = ("brushed_steel", "#d4d9df")
RUBBER = ("rubber", "#23262a")
MINT = ("painted_metal", "#86efac")
STRAW = ("painted_metal", "#f87171")
CHOC = ("painted_metal", "#78350f")


def build():
    parts = []
    with s3d.facets(8):
        for i, wx in enumerate((-140, 140)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cart_wheel_{i}", 110, 24), *RUBBER), x=wx, y=0, z=55, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("cart_body", 260, 180, 140), *PINK), z=90))
    parts.append(s3d.at(s3d.material(s3d.box("counter_top", 360, 220, 24), *CREAM), z=230))
    with s3d.facets(8):
        for i, tx in enumerate((-100, -34, 34, 100)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gelato_tub_{i}", 56, 40), *STEEL), x=tx, y=20, z=254))
    parts.append(s3d.at(s3d.material(s3d.box("cone_holder", 40, 40, 60), *MINT), x=140, y=-60, z=254))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_l", 16, 16, 120), *STEEL), x=-150, y=80, z=254))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_r", 16, 16, 120), *STEEL), x=150, y=80, z=254))
    parts.append(s3d.at(s3d.material(s3d.box("awning_cream", 360, 220, 24), *CREAM), z=316))
    parts.append(s3d.at(s3d.material(s3d.box("awning_pink_stripe", 120, 220, 24), *PINK), x=-120, z=316))
    parts.append(s3d.at(s3d.material(s3d.box("awning_pink_stripe_r", 120, 220, 24), *PINK), x=120, z=316))
    return s3d.assembly("party_ice_cream_cart_mini", *parts)
