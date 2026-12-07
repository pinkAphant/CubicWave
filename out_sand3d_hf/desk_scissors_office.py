"""Chunky Kolmo office scissors lying flat at z=0 with blade_pivot joint."""
import sand3d as s3d

STEEL = ("brushed_steel", "#CFD4DA")
TEAL = ("plastic", "#2C8F92")


def build():
    # Lower blade (z=0..10) + thumb loop handle
    blade_lower = s3d.at(
        s3d.material(s3d.wedge("blade_lower", 18, 124, 10, top=10), *STEEL),
        x=-4,
        y=-45,
        z=0,
    )
    with s3d.facets(10):
        thumb_outer = s3d.extrude("thumb_loop_outer", s3d.slot(76, 40), 10)
        thumb_cut = s3d.at(s3d.extrude("thumb_loop_cut", s3d.slot(52, 18), 20), x=0, y=0, z=-4)
        thumb_loop = s3d.at(
            s3d.material(s3d.cut(thumb_outer, thumb_cut), *TEAL),
            x=-18,
            y=64,
            z=0,
            rz=82,
        )

    # Upper blade (z=8..18) + wider finger loop handle
    blade_upper = s3d.at(
        s3d.material(s3d.wedge("blade_upper", 18, 124, 10, top=10), *STEEL),
        x=4,
        y=-45,
        z=8,
    )
    with s3d.facets(10):
        finger_outer = s3d.extrude("finger_loop_outer", s3d.slot(90, 46), 10)
        finger_cut = s3d.at(s3d.extrude("finger_loop_cut", s3d.slot(66, 24), 20), x=0, y=0, z=-4)
        finger_loop = s3d.at(
            s3d.material(s3d.cut(finger_outer, finger_cut), *TEAL),
            x=18,
            y=62,
            z=8,
            rz=98,
        )

    upper_grp = s3d.group("blade_upper_group", blade_upper, finger_loop)
    s3d.joint(
        "blade_pivot",
        upper_grp,
        on=s3d.bbox(blade_lower, "+Z"),
        kind="revolute",
        axis="Z",
        range=(0, 38),
    )

    return s3d.assembly("desk_scissors_office", blade_lower, thumb_loop, upper_grp)
