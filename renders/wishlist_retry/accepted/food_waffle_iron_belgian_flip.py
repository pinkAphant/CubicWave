"""Commercial rotary Belgian waffle maker on drip tray with golden waffle."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D8")
DARK = ("steel", "#23262C")
OAK = ("oak", "#D49B58")
RUBBER = ("rubber", "#1E2024")


def build():
    parts = []
    # Brushed steel base + drip tray (260 x 340 x 44 at z=0)
    base = s3d.at(s3d.material(s3d.box("waffle_base", 260, 340, 44), *STEEL), z=0)
    parts.append(base)

    # Lower hinged waffle plate + upper lid (z=44..156)
    lower_plate = s3d.at(s3d.material(s3d.box("lower_waffle_plate", 220, 290, 56), *DARK), z=44)
    upper_lid = s3d.at(s3d.material(s3d.box("upper_waffle_lid", 220, 290, 56), *DARK), z=100)
    parts.extend([lower_plate, upper_lid])

    # Cool-touch rubber handle on front (+Y)
    handle = s3d.at(s3d.material(s3d.box("cool_touch_handle", 140, 36, 24), *RUBBER), y=162, z=110)
    parts.append(handle)

    # Golden oak Belgian waffle resting beside on drip tray
    with s3d.facets(8):
        waffle = s3d.at(s3d.material(s3d.cylinder("golden_belgian_waffle", 150, 26), *OAK), x=0, y=-20, z=156)
        parts.append(waffle)

    return s3d.assembly("food_waffle_iron_belgian_flip", *parts)
