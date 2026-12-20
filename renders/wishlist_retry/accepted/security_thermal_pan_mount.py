"""Pole-mounted weatherproof thermal-imaging pan-tilt turret (440x480x1560mm)."""
import sand3d as s3d

STEEL = ("steel", "#45494E")
YOKE = ("painted_metal", "#D4CFC4")
HOUSING = ("painted_metal", "#2A2D32")
OPTIC = ("glass", "#384452")
LED = ("light", "#FF3B30")


def build():
    parts = []
    # Flange mast seated at z=0
    flange = s3d.at(s3d.material(s3d.box("mast_flange", 240, 240, 24), *STEEL), z=0)
    with s3d.facets(12):
        pole = s3d.at(s3d.material(s3d.cylinder("mast_pole", 72, 1340), *STEEL), z=24)
    parts.extend([flange, pole])

    # Motorized U-yoke
    yoke_base = s3d.at(s3d.material(s3d.box("yoke_base", 160, 160, 40), *YOKE), z=1364)
    yoke_l = s3d.at(s3d.material(s3d.box("yoke_arm_l", 28, 140, 156), *YOKE), x=-130, z=1380)
    yoke_r = s3d.at(s3d.material(s3d.box("yoke_arm_r", 28, 140, 156), *YOKE), x=130, z=1380)
    parts.extend([yoke_base, yoke_l, yoke_r])

    # Hooded dual-lens camera housing (440mm wide)
    cam_housing = s3d.at(s3d.material(s3d.box("cam_housing", 230, 260, 130), *HOUSING), z=1390)
    sun_hood = s3d.at(s3d.material(s3d.box("sun_hood", 250, 300, 20), *HOUSING), y=-20, z=1520)
    status_led = s3d.at(s3d.material(s3d.box("status_led", 24, 14, 24), *LED), y=-134, z=1480)
    parts.extend([cam_housing, sun_hood, status_led])

    with s3d.facets(14):
        lens_l = s3d.at(s3d.material(s3d.cylinder("germanium_lens_l", 74, 24), *OPTIC), x=-56, y=-128, z=1455, rx=90)
        lens_r = s3d.at(s3d.material(s3d.cylinder("germanium_lens_r", 74, 24), *OPTIC), x=56, y=-128, z=1455, rx=90)
    parts.extend([lens_l, lens_r])

    return s3d.assembly("security_thermal_pan_mount", *parts)
