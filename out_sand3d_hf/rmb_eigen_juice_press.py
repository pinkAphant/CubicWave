"""Countertop eigenfruit juice press with crimson cast-metal base, brass rack column, hinged press lever, and ceramic cup."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#B81D3A")
BRASS = ("brass", "#D4A842")
STEEL = ("brushed_steel", "#A6ACB2")
CERAMIC = ("ceramic", "#F2ECE1")
RUBBER = ("rubber", "#28282C")


def build():
    base = s3d.at(s3d.material(s3d.box("press_base", 220, 280, 36), *CRIMSON), z=0)

    with s3d.facets(12):
        # Ceramic catch cup with carved interior cavity
        cup_outer = s3d.at(s3d.cylinder("catch_cup", 110, 100), x=0, y=-50, z=36)
        cup = s3d.material(s3d.shell(cup_outer, 12, open="+Z"), *CERAMIC)

        # Rear column & head block
        column = s3d.at(s3d.material(s3d.cylinder("rack_column", 46, 360), *STEEL), x=0, y=80, z=36)
        head = s3d.at(s3d.material(s3d.box("press_head", 120, 160, 70), *CRIMSON), x=0, y=20, z=396)

        # Conical stainless strainer funnel suspended beneath head
        funnel = s3d.at(
            s3d.material(s3d.cone("strainer_funnel", 56, 70, d2=130), *STEEL),
            x=0,
            y=-50,
            z=180,
        )
        funnel_neck = s3d.at(
            s3d.material(s3d.cylinder("strainer_neck", 40, 146), *STEEL),
            x=0,
            y=-50,
            z=250,
        )

        # Hinged press lever arm + rubber handle grip
        arm = s3d.at(s3d.material(s3d.box("lever_arm", 24, 240, 24), *BRASS), x=72, y=-60, z=420)
        grip = s3d.at(s3d.material(s3d.cylinder("lever_grip", 36, 90), *RUBBER), x=72, y=-180, z=444)

    lever_group = s3d.group("press_lever_group", arm, grip)
    s3d.joint(
        "press_lever_hinge",
        lever_group,
        on=s3d.bbox(head, "+X+Y"),
        kind="revolute",
        axis="X",
        range=(-55, 15),
    )

    return s3d.assembly("rmb_eigen_juice_press", base, cup, column, head, funnel, funnel_neck, lever_group)
