"""Stylized low-poly theatrical confetti fog machine with 5L jug and carry handle."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#282C32")
JUG_PLASTIC = ("plastic", "#D8E8F0")
FLUID_BLUE = ("plastic", "#38B6FF")
NOZZLE = ("brass", "#D8A84E")


def build():
    parts = []
    # Heavy-duty dark metal chassis (480 x 340 x 260 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("fogger_chassis", 480, 340, 260), *DARK_METAL), z=0)
    parts.append(chassis)

    # Translucent 5L fluid jug mounted on top (+Y)
    jug = s3d.at(s3d.material(s3d.box("fluid_jug", 220, 180, 280), *JUG_PLASTIC), y=250, z=120)
    fluid = s3d.at(s3d.material(s3d.box("fluid_level", 190, 150, 160), *FLUID_BLUE), y=250, z=120)
    parts.extend([jug, fluid])

    # Front brass nozzle + vent grille
    with s3d.facets(12):
        nozzle = s3d.at(s3d.material(s3d.cylinder("front_nozzle", 64, 120), *NOZZLE), y=-160, z=130, rx=90)
        parts.append(nozzle)

    # Top carry handle
    handle_bar = s3d.at(s3d.material(s3d.box("carry_handle_bar", 240, 36, 36), *DARK_METAL), y=-60, z=320)
    leg_l = s3d.at(s3d.material(s3d.box("handle_leg_l", 36, 36, 64), *DARK_METAL), x=-102, y=-60, z=256)
    leg_r = s3d.at(s3d.material(s3d.box("handle_leg_r", 36, 36, 64), *DARK_METAL), x=102, y=-60, z=256)
    parts.extend([handle_bar, leg_l, leg_r])

    return s3d.assembly("ev_confetti_fog_glycol_fog_machine", *parts)
