"""Benchtop pneumatic robotic pick-and-place arm with twin-cylinder boom and parallel gripper jaws."""
import sand3d as s3d

ALU = ("aluminium", "#969CA2")
BLUE = ("painted_metal", "#2E5A88")
STEEL = ("brushed_steel", "#AEB4BA")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    # Rotary turret base seated at z=0
    with s3d.facets(14):
        turret_base = s3d.at(s3d.material(s3d.cylinder("turret_base", 220, 48), *ALU), z=0)
        turret_ring = s3d.at(s3d.material(s3d.cylinder("turret_collar", 160, 36), *BLUE), z=48)
        parts.extend([turret_base, turret_ring])

    # Twin-cylinder boom arm
    for side, sx in [("left", -64), ("right", 64)]:
        boom = s3d.at(s3d.material(s3d.box(f"boom_cylinder_{side}", 44, 320, 44), *BLUE), x=sx, y=20, z=140)
        parts.append(boom)

    # Boom cross-head
    cross_head = s3d.at(s3d.material(s3d.box("boom_cross_head", 180, 64, 56), *ALU), y=160, z=132)
    parts.append(cross_head)

    # Parallel gripper jaws
    for side, sx in [("left", -56), ("right", 56)]:
        jaw = s3d.at(s3d.material(s3d.box(f"gripper_jaw_{side}", 24, 48, 140), *STEEL), x=sx, y=160, z=0)
        pad = s3d.at(s3d.material(s3d.box(f"gripper_pad_{side}", 12, 40, 60), *RUBBER), x=sx + (16 if sx > 0 else -16), y=160, z=20)
        parts.extend([jaw, pad])

    return s3d.assembly("robotics_pneumatic_claw_arm", *parts)
