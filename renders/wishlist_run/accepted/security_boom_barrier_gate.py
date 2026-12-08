"""Checkpoint motorized boom-barrier gate with counterweight boom arm."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
ALU = ("aluminium", "#E4E2DA")
RED = ("painted_metal", "#C43228")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    # Yellow motor pedestal cabinet (480 x 420 x 1080)
    base_plate = s3d.at(s3d.material(s3d.box("pedestal_base_plate", 480, 420, 40), *STEEL), x=-120, z=0)
    cabinet = s3d.at(s3d.material(s3d.box("motor_pedestal_cabinet", 420, 360, 1040), *YELLOW), x=-120, z=40)
    parts.extend([base_plate, cabinet])

    # Counterweight boom arm on revolute hinge
    with s3d.facets(12):
        hub = s3d.at(s3d.material(s3d.cylinder("boom_hinge_hub", 140, 180), *STEEL), x=-120, y=90, z=920, rx=90)
        counterweight = s3d.at(s3d.material(s3d.box("boom_counterweight", 160, 140, 160), *RED), x=-120, y=220, z=840)
        boom_alu = s3d.at(s3d.material(s3d.box("boom_arm_alu", 2400, 70, 70), *ALU), x=1120, y=-20, z=885)
        boom_red = s3d.at(s3d.material(s3d.box("boom_arm_red", 2400, 74, 24), *RED), x=1120, y=-20, z=908)
        boom_group = s3d.group("boom_arm_group", hub, counterweight, boom_alu, boom_red)
        parts.append(s3d.joint("boom_arm_hinge", boom_group, on=s3d.bbox(cabinet, "+X+Z"), kind="revolute", axis="Y", range=(0, 88)))

    return s3d.assembly("security_boom_barrier_gate", *parts)
