"""Classic horned dual-analog gamepad controller with thumbsticks, D-pad, and shoulder bumpers."""
import sand3d as s3d

CHARCOAL = ("plastic", "#262A30")
RUBBER_BLK = ("rubber", "#1A1D21")
BTN_RED = ("glossy_plastic", "#D93B34")
BTN_BLUE = ("glossy_plastic", "#386FC9")
BTN_GREEN = ("glossy_plastic", "#3AA65C")
BTN_YELLOW = ("glossy_plastic", "#E8B838")


def build():
    parts = []
    # Center bridge housing (z = 6..38)
    parts.append(s3d.at(s3d.material(s3d.box("center_bridge", 116, 52, 32), *CHARCOAL), y=14, z=6))

    # Twin angled grip horns (flat at z = 0..30, total X ~ 158 mm, Y ~ 102 mm, Z = 56 mm)
    grip_l = s3d.material(s3d.box("grip_horn_left", 32, 62, 30), *CHARCOAL)
    grip_r = s3d.material(s3d.box("grip_horn_right", 32, 62, 30), *CHARCOAL)
    parts.append(s3d.at(grip_l, x=-56, y=-23, z=0, rz=14))
    parts.append(s3d.at(grip_r, x=56, y=-23, z=0, rz=-14))

    with s3d.facets(8):

        # Dual domed black rubber analog thumbsticks (z = 36..56)
        for side, sx in (("left", -22), ("right", 22)):
            stem = s3d.material(s3d.cylinder(f"stick_stem_{side}", 12, 14), *RUBBER_BLK)
            cap = s3d.material(s3d.cylinder(f"stick_cap_{side}", 24, 10), *RUBBER_BLK)
            parts.append(s3d.at(stem, x=sx, y=-2, z=36))
            parts.append(s3d.at(cap, x=sx, y=-2, z=46))

    # Cross D-pad on left (non-overlapping 3-piece cross, z = 36..46)
    parts.append(s3d.at(s3d.material(s3d.box("dpad_vert", 10, 26, 10), *RUBBER_BLK), x=-44, y=14, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_left", 10, 10, 10), *RUBBER_BLK), x=-54, y=14, z=36))
    parts.append(s3d.at(s3d.material(s3d.box("dpad_right", 10, 10, 10), *RUBBER_BLK), x=-34, y=14, z=36))

    # 4 colored action buttons on right
    with s3d.facets(6):
        btns = [
            (44, 24, BTN_YELLOW), (44, 4, BTN_GREEN),
            (34, 14, BTN_BLUE), (54, 14, BTN_RED),
        ]
        for idx, (bx, by, bmat) in enumerate(btns, 1):
            btn = s3d.material(s3d.cylinder(f"action_btn_{idx}", 10, 10), *bmat)
            parts.append(s3d.at(btn, x=bx, y=by, z=36))

    # Twin shoulder bumper bars
    parts.append(s3d.at(s3d.material(s3d.box("bumper_left", 36, 14, 18), *RUBBER_BLK), x=-38, y=38, z=22))
    parts.append(s3d.at(s3d.material(s3d.box("bumper_right", 36, 14, 18), *RUBBER_BLK), x=38, y=38, z=22))

    return s3d.assembly("game_controller_dual_analog", *parts)
