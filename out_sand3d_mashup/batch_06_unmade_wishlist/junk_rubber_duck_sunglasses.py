"""Cool yellow rubber duck wearing black sunglasses and a backwards cap (95x75x96 mm)."""
import sand3d as s3d

YELLOW = ("rubber", "#FFD426")
ORANGE = ("rubber", "#F26B1D")
SHADES = ("glossy_plastic", "#181A1E")
CAP = ("plastic", "#D42626")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.sphere("cool_body", 72), *YELLOW))
        parts.append(s3d.at(s3d.material(s3d.sphere("cool_head", 48), *YELLOW), x=-18, z=48))
        parts.append(s3d.at(s3d.material(s3d.sphere("cap_dome", 44), *CAP), x=-16, z=66))
    parts.append(s3d.at(s3d.material(s3d.box("cap_brim", 24, 34, 6), *CAP), x=12, z=84))
    parts.append(s3d.at(s3d.material(s3d.box("shades_bar", 14, 44, 12), *SHADES), x=-38, z=72))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("cool_bill", 24, 24, 12), *ORANGE), 3), x=-44, z=58))
    return s3d.assembly("junk_rubber_duck_sunglasses", *parts)
