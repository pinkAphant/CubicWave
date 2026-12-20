"""520x520x680 mm stylized low-poly concession cart (beverage dispenser jug) seated at z=0: cylindrical
`s3d.facets(12)` orange 10-gallon stadium water cooler with white screw lid and push spigot."""
import sand3d as s3d

ORANGE = ("plastic", "#E86820")
WHITE = ("plastic", "#F4F4F0")
STEEL = ("brushed_steel", "#C4CCD2")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cooler_body", 520, 540), *ORANGE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("screw_lid", 520, 60), *WHITE), z=540))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lid_knob", 120, 80), *WHITE), z=600))
    parts.append(s3d.at(s3d.material(s3d.box("spigot_body", 44, 110, 44), *WHITE), y=-285, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("spigot_pusher", 30, 30, 60), *STEEL), y=-330, z=140))
    return s3d.assembly("ev_concession_cart_beverage_dispenser_jug", *parts)
