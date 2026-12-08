"""Walnut pour-over coffee drip station with glass server, gooseneck kettle, and scale."""
import sand3d as s3d

WALNUT = ("walnut", "#5A3820")
GLASS = ("glass", "#E6F4FA")
KETTLE = ("painted_metal", "#1E2024")
SCALE = ("plastic", "#2A2E34")
LED = ("light", "#FF4238")


def build():
    parts = []
    # Walnut stand base + rear vertical support arm
    parts.append(s3d.at(s3d.material(s3d.box("stand_base", 360, 220, 24), *WALNUT), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_rear_post", 48, 48, 236), *WALNUT), x=140, y=70, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("stand_top_arm", 220, 60, 24), *WALNUT), x=40, y=50, z=236))

    # Digital scale on base
    parts.append(s3d.at(s3d.material(s3d.box("digital_scale", 160, 160, 22), *SCALE), x=-60, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("scale_led", 48, 12, 8), *LED), x=-60, y=-60, z=40))

    # Glass carafe + V60 dripper on scale
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("glass_carafe", 110, 110, d2=140), *GLASS), x=-60, z=46))
        parts.append(s3d.at(s3d.material(s3d.cone("v60_dripper", 44, 76, d2=124), *GLASS), x=-60, z=156))

    # Matte black gooseneck kettle on top arm
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("kettle_body", 140, 110), *KETTLE), x=100, y=20, z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("kettle_lid", 140, 24, d2=40), *KETTLE), x=100, y=20, z=230))
        parts.append(s3d.at(s3d.material(s3d.torus("kettle_handle", 110, 14), *KETTLE), x=100, y=20, z=175, rx=90))

    return s3d.assembly("food_pourover_coffee_bar_stand", *parts)
