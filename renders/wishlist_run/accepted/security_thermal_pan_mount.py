"""Pole-mounted weatherproof thermal-imaging pan-tilt turret."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
YOKE = ("painted_metal", "#D4CFC4")
HOOD = ("painted_metal", "#2A2D32")
GLASS = ("glass", "#384452")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_base", 220, 24), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_bolt_1", 24, 36), *STEEL), x=80, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_bolt_2", 24, 36), *STEEL), x=-80, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_bolt_3", 24, 36), *STEEL), y=80, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("flange_bolt_4", 24, 36), *STEEL), y=-80, z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pole_mast", 76, 1240), *STEEL), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pan_collar", 110, 48), *STEEL), z=1264))

    parts.append(s3d.at(s3d.material(s3d.box("yoke_base", 240, 180, 32), *YOKE), z=1312))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_arm_l", 28, 140, 180), *YOKE), x=-106, z=1344))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_arm_r", 28, 140, 180), *YOKE), x=106, z=1344))

    parts.append(s3d.at(s3d.material(s3d.box("cam_housing", 184, 240, 140), *HOOD), z=1360))
    parts.append(s3d.at(s3d.material(s3d.box("sun_hood", 204, 110, 20), *HOOD), y=-140, z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("hood_drop_l", 16, 90, 60), *HOOD), x=-94, y=-140, z=1420))
    parts.append(s3d.at(s3d.material(s3d.box("hood_drop_r", 16, 90, 60), *HOOD), x=94, y=-140, z=1420))

    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("germanium_optic", 76, 24), *GLASS), y=-120, z=1430, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ir_sensor", 44, 24), *GLASS), x=56, y=-120, z=1430, rx=90))

    return s3d.assembly("security_thermal_pan_mount", *parts)
