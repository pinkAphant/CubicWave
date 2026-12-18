"""Autonomous solar-powered desert radio repeater pole."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
BOX = ("painted_metal", "#C6BFB0")
GLASS = ("glass", "#1E324A")
PLASTIC = ("plastic", "#DCD8CC")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_base", 260, 40), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mast_pole", 90, 2610), *STEEL), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stick_antenna", 24, 1200), *PLASTIC), x=220, z=1450))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stick_base", 44, 60), *STEEL), x=220, z=1400))
        parts.append(s3d.at(s3d.material(s3d.box("battery_box", 260, 200, 320), *BOX), x=140, z=1100))
        parts.append(s3d.at(s3d.material(s3d.box("solar_panel", 620, 420, 24), *GLASS), x=-240, z=1850, ry=-28))
    return s3d.assembly("sat_dish_repeater_solar_pole", *parts)
