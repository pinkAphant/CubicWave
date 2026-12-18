"""Gravity-clamp desktop Qi phone cradle with ball-joint neck and spring arms."""
import sand3d as s3d

PLASTIC = ("plastic", "#262930")
RUBBER = ("rubber", "#353942")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    # Weighted base (94 x 88 x 24) with carved USB-C pass-through slot
    base = s3d.at(s3d.material(s3d.box("weighted_base", 94, 88, 24), *PLASTIC), z=0)
    usb_cut = s3d.at(s3d.box("usb_c_slot", 16, 24, 16), x=0, y=38, z=4)
    base = s3d.cut(base, usb_cut)
    parts.append(base)

    # Ball-joint neck connecting base to cradle backplate
    with s3d.facets(8):
        ball = s3d.at(s3d.material(s3d.sphere("ball_joint", 24), *STEEL), x=0, y=12, z=24)
        neck = s3d.at(s3d.material(s3d.box("neck_stem", 18, 18, 36), *PLASTIC), x=0, y=12, z=36)
        parts.extend([ball, neck])

    # Cradle backplate (z = 64..112)
    backplate = s3d.at(s3d.material(s3d.box("back_plate", 76, 14, 48), *PLASTIC), x=0, y=18, z=64)
    parts.append(backplate)

    # Bottom cradle shelf & spring-loaded rubber side grip arms
    shelf = s3d.at(s3d.material(s3d.box("bottom_shelf", 76, 28, 12), *PLASTIC), x=0, y=0, z=64)
    parts.append(shelf)
    for side, sx in [("left", -34), ("right", 34)]:
        arm = s3d.at(s3d.material(s3d.box(f"grip_arm_{side}", 14, 22, 44), *RUBBER), x=sx, y=4, z=76)
        parts.append(arm)

    return s3d.assembly("qi_charger_car_cradle", *parts)
