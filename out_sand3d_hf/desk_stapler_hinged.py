"""Iconic crimson heavy desktop stapler (44x168x64mm) with arm_hinge joint."""
import sand3d as s3d

RUBBER = ("rubber", "#232629")
STEEL = ("brushed_steel", "#CFD4DA")
CRIMSON = ("painted_metal", "#C92D26")


def build():
    foot_pad = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("rubber_foot_pad", 44, 168, 12), 2), *RUBBER),
        x=0,
        y=0,
        z=0,
    )
    base_body = s3d.at(
        s3d.material(s3d.box("steel_base_channel", 36, 152, 16), *STEEL),
        x=0,
        y=2,
        z=12,
    )
    anvil_plate = s3d.at(
        s3d.material(s3d.box("front_anvil_plate", 32, 34, 10), *STEEL),
        x=0,
        y=-58,
        z=26,
    )
    hinge_yoke = s3d.at(
        s3d.material(s3d.box("rear_hinge_yoke", 38, 26, 22), *STEEL),
        x=0,
        y=64,
        z=26,
    )

    arm_body = s3d.at(
        s3d.material(s3d.chamfer(s3d.box("staple_magazine_arm", 42, 164, 26), 4), *CRIMSON),
        x=0,
        y=-2,
        z=38,
    )
    s3d.joint(
        "arm_hinge",
        arm_body,
        on=s3d.bbox(hinge_yoke, "+Y+Z"),
        kind="revolute",
        axis="X",
        range=(0, 75),
    )

    return s3d.assembly(
        "desk_stapler_hinged",
        foot_pad,
        base_body,
        anvil_plate,
        hinge_yoke,
        arm_body,
    )
