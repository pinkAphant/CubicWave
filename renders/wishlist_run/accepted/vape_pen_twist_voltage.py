"""Variable-voltage brushed_steel battery pen seated at z=0."""
import sand3d as s3d

STEEL = ("brushed_steel", "#8C949C")
CHROME = ("chrome", "#C4CCD4")
GLASS = ("glass", "#D4EEF4")
BUTTON = ("plastic", "#22262C")


def build():
    with s3d.facets(12):
        dial = s3d.at(
            s3d.material(s3d.cylinder("knurled_dial_ring", 20, 14), *CHROME),
            z=0,
        )
        battery = s3d.at(
            s3d.material(s3d.cylinder("steel_battery_body", 18, 76), *STEEL),
            z=14,
        )
        button = s3d.at(
            s3d.material(s3d.cylinder("fire_button", 10, 10), *BUTTON),
            z=90,
        )
        tank = s3d.at(
            s3d.material(s3d.cylinder("clearomizer_tank", 18, 32), *GLASS),
            z=100,
        )
        mouthpiece = s3d.at(
            s3d.material(s3d.cone("drip_tip", 16, 6, d2=10), *BUTTON),
            z=132,
        )

    return s3d.assembly("vape_pen_twist_voltage", dial, battery, button, tank, mouthpiece)
