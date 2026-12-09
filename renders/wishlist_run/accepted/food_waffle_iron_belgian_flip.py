"""Commercial rotary Belgian waffle maker on drip tray with golden waffle beside it."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8D0D8")
DARK = ("steel", "#23262C")
OAK = ("oak", "#D49B58")
CRUST = ("oak", "#B87333")


def build():
    parts = []
    # Brushed steel base + drip tray
    base = s3d.at(s3d.material(s3d.box("waffle_base", 260, 340, 48), *STEEL), z=0)
    tray = s3d.at(s3d.material(s3d.box("drip_tray", 220, 280, 16), *DARK), z=48)
    parts.extend([base, tray])

    # Lower waffle plate + hinged upper plate + cool-touch handle
    lower = s3d.at(s3d.material(s3d.box("lower_plate", 220, 280, 24), *DARK), z=64)
    upper = s3d.at(s3d.material(s3d.box("upper_plate", 220, 280, 24), *DARK), z=110)
    handle = s3d.at(s3d.material(s3d.box("cool_handle", 180, 32, 24), *DARK), y=-154, z=110)
    parts.extend([lower, upper, handle])

    # Golden Belgian waffle beside it
    with s3d.facets(8):
        waffle = s3d.at(s3d.material(s3d.cylinder("golden_waffle", 180, 26), *OAK), x=0, y=20, z=64)
        parts.append(waffle)

    return s3d.assembly("food_waffle_iron_belgian_flip", *parts)
