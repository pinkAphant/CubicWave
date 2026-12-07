"""Holiday mug filled with hot cocoa, whipped cream, marshmallows, and cinnamon stick (120x95x125 mm)."""
import sand3d as s3d

MUG = ("ceramic", "#1E6B3A")
COCOA = ("ceramic", "#4A2816")
CREAM = ("snow", "#FAF7F0")
CINN = ("bark", "#7A4220")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("cocoa_mug", 90, 96), *MUG))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cocoa_liquid", 80, 12), *COCOA), z=82))
        parts.append(s3d.at(s3d.material(s3d.sphere("whipped_dome", 56), *CREAM), z=76))
        parts.append(s3d.at(s3d.material(s3d.torus("cocoa_handle", 54, 12), *MUG), x=48, z=30, rx=90))
    for i, (mx, my) in enumerate(((-16, -10), (14, -12), (2, 16))):
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"marshmallow_{i}", 16, 18), *CREAM), x=mx, y=my, z=104))
    parts.append(s3d.at(s3d.material(s3d.cylinder("cinnamon_stick", 10, 56), *CINN), x=16, y=8, z=90, ry=25))
    return s3d.assembly("xmas_mug_hot_cocoa_marshmallows", *parts)
