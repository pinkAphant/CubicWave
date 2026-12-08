"""Stylized low-poly squirrel-cage theatrical wind machine on caster cradle."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A5C9A")
STEEL = ("steel", "#C4CCD4")
DARK = ("steel", "#22262C")
RUBBER = ("rubber", "#1C1F24")


def build():
    parts = []
    # 4 caster wheels at z=0..80 (ry=90 centers Z at h/2)
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-280, -240), (280, -240), (-280, 240), (280, 240))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"caster_{i}", 80, 48), *DARK), x=wx - 24, y=wy, z=40, ry=90))

    # Base cradle frame at z=80..140
    parts.append(s3d.at(s3d.material(s3d.box("cradle_base", 640, 560, 60), *BLUE), z=80))

    # Twin side support struts (z=140..420)
    parts.append(s3d.at(s3d.material(s3d.box("strut_l", 44, 44, 280), *BLUE), x=-240, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("strut_r", 44, 44, 280), *BLUE), x=240, z=140))

    # Squirrel-cage blower drum (d=440, z=440..880)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.tube("blower_drum", 440, 380, 440), *BLUE), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("intake_mesh", 384, 20), *STEEL), z=440))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_hub", 120, 120), *DARK), z=440))

    return s3d.assembly("ev_confetti_fog_stage_wind_blower", *parts)
