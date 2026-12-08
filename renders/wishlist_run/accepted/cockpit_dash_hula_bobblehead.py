"""Retro dashboard hula-dancer bobble figurine seated at z=0."""
import sand3d as s3d

PLASTIC_DARK = ("plastic", "#242628")
SKIN = ("plastic", "#d8a478")
SKIRT = ("fabric", "#52a848")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("hula_base", 110, 16), *PLASTIC_DARK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hula_legs", 24, 44), *SKIN), z=16))
        parts.append(s3d.at(s3d.material(s3d.cone("grass_skirt", 76, 48, d2=36), *SKIRT), z=56))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hula_torso", 36, 42), *SKIN), z=100))
        parts.append(s3d.at(s3d.material(s3d.sphere("hula_head", 48), *SKIN), z=142))
    # Arms raised in hula pose
    parts.append(s3d.at(s3d.material(s3d.box("hula_arm_l", 12, 12, 48), *SKIN), x=-24, z=118, ry=-20))
    parts.append(s3d.at(s3d.material(s3d.box("hula_arm_r", 12, 12, 48), *SKIN), x=24, z=118, ry=20))
    return s3d.assembly("cockpit_dash_hula_bobblehead", *parts)
