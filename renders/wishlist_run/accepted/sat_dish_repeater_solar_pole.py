"""Autonomous solar-powered desert radio repeater pole."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
BOX = ("painted_metal", "#C6BFB0")
GLASS = ("glass", "#1E324A")
STICK = ("plastic", "#DCD8CC")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_base", 260, 40), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 72, 2610), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stick_whip", 24, 1100), *STICK), z=1550))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stick_tip", 14, 120), *STICK), z=2650))

    parts.append(s3d.at(s3d.material(s3d.box("battery_box", 240, 180, 320), *BOX), y=110, z=1100))
    parts.append(s3d.at(s3d.material(s3d.box("solar_panel", 740, 24, 480), *GLASS), y=-120, z=1650, rx=-35))
    return s3d.assembly("sat_dish_repeater_solar_pole", *parts)
