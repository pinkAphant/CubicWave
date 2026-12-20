"""Laminated boomerang resting upright on a grooved oak display stand."""
import sand3d as s3d

OAK = ("oak", "#B5733A")
WALNUT = ("walnut", "#4E301B")
RED = ("painted_metal", "#C9342C")
CREAM = ("painted_metal", "#F2E8D0")

WING_LEN = 320
WING_THICK = 24


def build():
    parts = []
    # Slotted walnut base seated at z=0
    base = s3d.at(s3d.material(s3d.box("walnut_stand_base", 180, 120, 24), *WALNUT), z=0)
    slot = s3d.at(s3d.box("stand_slot_tool", 32, 24, 20), y=-48, z=10)
    parts.append(s3d.cut(base, slot))

    # Oak V-shaped airfoil wing resting upright in slot
    arm_l = s3d.at(
        s3d.material(s3d.box("boomerang_arm_l", 170, WING_THICK, 48), *OAK),
        x=-82, y=0, z=16, ry=-14,
    )
    arm_r = s3d.at(
        s3d.material(s3d.box("boomerang_arm_r", 170, WING_THICK, 48), *OAK),
        x=82, y=0, z=16, ry=14,
    )
    parts.extend([arm_l, arm_r])

    # Painted stripes on wing tips
    for side, sx, ang in [("l", -136, -14), ("r", 136, 14)]:
        stripe = s3d.at(
            s3d.material(s3d.box(f"wing_stripe_{side}", 24, WING_THICK + 4, 44), *RED),
            x=sx, y=0, z=18, ry=ang,
        )
        parts.append(stripe)

    return s3d.assembly("hobby_boomerang_stand_wood", *parts)
