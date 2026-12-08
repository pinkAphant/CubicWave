"""Automatic parking/toll barrier gate with striped boom arm."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4A424")
ALU = ("aluminium", "#EAE8E0")
RED = ("painted_metal", "#C82824")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    # Base plate and motor pedestal
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 480, 480, 40), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("motor_pedestal", 340, 340, 960), *YELLOW), z=40))
    parts.append(s3d.at(s3d.material(s3d.box("motor_cap", 360, 360, 140), *STEEL), z=1000))

    # Striped boom arm (3000 mm long, 80x80 cross-section)
    with s3d.facets(8):
        arm_core = s3d.at(s3d.material(s3d.cylinder("boom_arm", 80, 3000), *ALU), x=170, z=1060, ry=90)
        parts.append(arm_core)
        for i in range(6):
            stripe = s3d.at(s3d.material(s3d.cylinder(f"boom_stripe_{i}", 86, 220), *RED), x=320 + i * 480, z=1060, ry=90)
            parts.append(stripe)

    arm_grp = s3d.group("barrier_arm_group", *parts[3:])
    s3d.joint("arm_raise", arm_grp, on=s3d.bbox(parts[2], "+X+Z"), kind="revolute", axis="X", range=(0, 85))

    return s3d.assembly("roadside_toll_gate_barrier_arm", *parts[:3], arm_grp)
