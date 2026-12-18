"""Benchtop pneumatic robotic pick-and-place arm with parallel gripper jaws."""
import sand3d as s3d

ALU = ("aluminium", "#969CA2")
BLUE = ("painted_metal", "#2E5A88")
STEEL = ("brushed_steel", "#AEB4BA")
RUBBER = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(14):
        # Rotary turret base plate (320x420x540 total)
        turret = s3d.at(s3d.material(s3d.cylinder("turret_base_plate", 320, 48), *ALU), z=0)
        turret_collar = s3d.at(s3d.material(s3d.cylinder("turret_collar", 220, 80), *BLUE), z=48)
        parts.extend([turret, turret_collar])

        # Twin-cylinder boom arm uprights + crossbeam
        for side, sx in [("left", -110), ("right", 110)]:
            upright = s3d.at(
                s3d.material(s3d.box(f"boom_upright_{side}", 48, 48, 320), *BLUE),
                x=sx,
                y=40,
                z=128,
            )
            parts.append(upright)

        crossbeam = s3d.at(
            s3d.material(s3d.box("boom_crossbeam", 268, 56, 56), *BLUE),
            x=0,
            y=40,
            z=448,
        )
        parts.append(crossbeam)

        # Pneumatic gripper head + parallel brushed_steel jaws
        gripper_head = s3d.at(
            s3d.material(s3d.box("pneumatic_gripper_head", 140, 120, 96), *ALU),
            x=0,
            y=40,
            z=352,
        )
        parts.append(gripper_head)

        for side, sx in [("left", -56), ("right", 56)]:
            jaw = s3d.at(
                s3d.material(s3d.box(f"gripper_jaw_{side}", 24, 32, 140), *STEEL),
                x=sx,
                y=40,
                z=212,
            )
            jaw_pad = s3d.at(
                s3d.material(s3d.box(f"gripper_pad_{side}", 12, 36, 48), *RUBBER),
                x=sx + (18 if sx > 0 else -18),
                y=40,
                z=240,
            )
            parts.extend([jaw, jaw_pad])

    return s3d.assembly("robotics_pneumatic_claw_arm", *parts)
