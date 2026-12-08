"""Dwarven Steam Automaton Core 820x820x1380 mm seated at z=0: brass riveted spherical boiler torso on steel tripod legs with copper exhaust pipes and glowing amber eye."""
import sand3d as s3d

BRASS = ("brass", "#c89844")
STEEL = ("steel", "#383e46")
COPPER = ("copper", "#c46e38")
EYE = ("light", "#ffaa22")


def build():
    parts = []
    with s3d.facets(10):
        for i in range(3):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 420), *STEEL), x=0, y=220, z=24, rx=-24, rz=i * 120))
        parts.append(s3d.at(s3d.material(s3d.sphere("boiler_torso", 560), *BRASS), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("neck_collar", 200, 90), *STEEL), z=940))
        parts.append(s3d.at(s3d.material(s3d.sphere("head_dome", 260), *BRASS), z=1020))
        parts.append(s3d.at(s3d.material(s3d.box("eye_bar", 180, 40, 44), *EYE), y=-120, z=1140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_pipe_l", 70, 340), *COPPER), x=-220, y=60, z=860))
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_pipe_r", 70, 340), *COPPER), x=220, y=60, z=860))
    return s3d.assembly("arcane_dwarven_automaton_core", *parts)
