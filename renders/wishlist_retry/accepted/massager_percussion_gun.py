"""T-handle percussion massage gun seated on a charging cradle."""
import sand3d as s3d

PLASTIC = ("plastic", "#282B30")
RUBBER = ("rubber", "#383C44")
ALU = ("aluminium", "#5A6270")
CYAN = ("light", "#48C8FF")
FOAM = ("foam", "#222428")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.cylinder("charging_cradle", 68, 18), *PLASTIC))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rubber_grip", 40, 120), *RUBBER), z=18))
        parts.append(s3d.at(s3d.material(s3d.cylinder("motor_barrel", 62, 110), *ALU), z=138))
        parts.append(s3d.at(s3d.material(s3d.cylinder("speed_ring", 66, 12), *CYAN), z=248))
    parts.append(s3d.at(s3d.material(s3d.box("u_fork_base", 110, 34, 18), *FOAM), z=110))
    parts.append(s3d.at(s3d.material(s3d.box("u_fork_arm_l", 22, 34, 100), *FOAM), x=-44, z=128))
    parts.append(s3d.at(s3d.material(s3d.box("u_fork_arm_r", 22, 34, 100), *FOAM), x=44, z=128))
    return s3d.assembly("massager_percussion_gun", *parts)
