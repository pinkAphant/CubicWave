"""Tracked EOD bomb-disposal robot with articulated manipulator arm."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583E")
RUBBER = ("rubber", "#222426")
ALU = ("aluminium", "#969CA2")
STEEL = ("brushed_steel", "#7A828A")
LED = ("light", "#FF3B30")


def build():
    parts = []
    # Twin rubber tank-tread pods flanking olive chassis
    for side, sx in [("left", -245), ("right", 245)]:
        pod = s3d.at(s3d.material(s3d.box(f"tread_pod_{side}", 110, 620, 180), *RUBBER), x=sx, z=0)
        parts.append(pod)
        for i, wy in enumerate([-190, 0, 190]):
            wheel = s3d.at(
                s3d.material(s3d.box(f"tread_roller_{side}_{i}", 116, 90, 90), *STEEL),
                x=sx, y=wy, z=45,
            )
            parts.append(wheel)

    chassis = s3d.at(s3d.material(s3d.box("olive_chassis", 400, 680, 220), *OLIVE), z=120)
    parts.append(chassis)

    # Articulated 3-segment aluminium manipulator arm with pincer claw
    arm_base = s3d.at(s3d.material(s3d.box("arm_turret", 160, 160, 80), *STEEL), y=-180, z=340)
    arm_seg1 = s3d.at(s3d.material(s3d.box("arm_seg_1", 64, 260, 64), *ALU), y=-280, z=380)
    arm_seg2 = s3d.at(s3d.material(s3d.box("arm_seg_2", 56, 220, 56), *ALU), y=-460, z=320, rx=24)
    claw_l = s3d.at(s3d.material(s3d.box("pincer_claw_l", 20, 90, 48), *STEEL), x=-36, y=-580, z=270)
    claw_r = s3d.at(s3d.material(s3d.box("pincer_claw_r", 20, 90, 48), *STEEL), x=36, y=-580, z=270)
    parts.extend([arm_base, arm_seg1, arm_seg2, claw_l, claw_r])

    # Mast camera
    with s3d.facets(14):
        mast = s3d.at(s3d.material(s3d.cylinder("camera_mast", 36, 240), *STEEL), x=120, y=220, z=340)
        cam_head = s3d.at(s3d.material(s3d.box("camera_head", 110, 70, 70), *OLIVE), x=120, y=220, z=580)
        cam_eye = s3d.at(s3d.material(s3d.box("camera_lens", 44, 20, 44), *LED), x=120, y=180, z=593)
        parts.extend([mast, cam_head, cam_eye])

    return s3d.assembly("robotics_tracked_bomb_bot", *parts)
