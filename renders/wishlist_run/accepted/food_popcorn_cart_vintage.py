"""Vintage red-and-gold carnival popcorn cart on spoked wheels (780x560x1580 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#B81D24")
GOLD = ("brass", "#E0B43E")
GLASS = ("glass", "#E6F4FA")
POPCORN = ("snow", "#FFF4B8")
TIRE = ("rubber", "#222428")


def build():
    parts = []
    with s3d.facets(8):
        for i, (wx, sy) in enumerate(((-240, -1), (-240, 1), (240, -1), (240, 1))):
            wheel = s3d.at(s3d.material(s3d.torus(f"cart_wheel_{i}", 220, 36), *TIRE),
                           x=wx, y=sy * 262, z=128, rx=90)
            hub = s3d.at(s3d.material(s3d.cylinder(f"wheel_hub_{i}", 90, 40), *GOLD),
                         x=wx, y=sy * 262 - 20, z=128, rx=90)
            parts += [wheel, hub]
    body = s3d.at(s3d.material(s3d.box("cart_body", 780, 480, 620), *RED), z=120)
    parts.append(body)
    # glass windowed popper cabinet
    cab = s3d.at(s3d.material(s3d.box("popper_cabinet", 560, 380, 420), *GLASS), z=740)
    parts.append(cab)
    with s3d.facets(8):
        kettle = s3d.at(s3d.material(s3d.sphere("brass_kettle", 260), *GOLD), x=-120, z=800)
        mound = s3d.at(s3d.material(s3d.dome("popcorn_mound", 300, 140), *POPCORN), x=120, z=1160)
        parts += [kettle, mound]
    # striped canopy roof
    roof = s3d.at(s3d.material(s3d.box("canopy_roof", 820, 520, 60), *GOLD), z=1520)
    parts.append(roof)
    return s3d.assembly("food_popcorn_cart_vintage", *parts)
