"""T-handle percussion massage gun seated on a charging cradle."""
import sand3d as s3d

PLASTIC = ("plastic", "#282B30")
RUBBER = ("rubber", "#383C44")
ALU = ("aluminium", "#5A6270")
LIGHT = ("light", "#48C8FF")
FOAM = ("foam", "#222428")


def build():
    parts = []
    # Charging cradle seated at z=0
    cradle = s3d.at(s3d.material(s3d.box("charging_cradle", 110, 68, 24), *PLASTIC), x=0, y=0, z=0)
    parts.append(cradle)

    # Rubber textured grip handle
    grip = s3d.at(s3d.material(s3d.box("rubber_grip", 36, 36, 110), *RUBBER), x=0, y=0, z=24)
    parts.append(grip)

    # Rear speed ring (light)
    with s3d.facets(12):
        ring = s3d.at(s3d.material(s3d.cylinder("speed_ring", 48, 14), *LIGHT), x=0, y=0, z=134)
        parts.append(ring)

        # Aluminium motor barrel
        barrel = s3d.at(s3d.material(s3d.cylinder("motor_barrel", 56, 110), *ALU), x=0, y=0, z=148)
        parts.append(barrel)

    # U-fork foam head
    fork_base = s3d.at(s3d.material(s3d.box("u_fork_base", 68, 32, 24), *FOAM), x=0, y=0, z=204)
    fork_l = s3d.at(s3d.material(s3d.box("u_fork_prong_l", 18, 32, 48), *FOAM), x=-25, y=0, z=204)
    fork_r = s3d.at(s3d.material(s3d.box("u_fork_prong_r", 18, 32, 48), *FOAM), x=25, y=0, z=204)
    parts.extend([fork_base, fork_l, fork_r])

    return s3d.assembly("massager_percussion_gun", *parts)
