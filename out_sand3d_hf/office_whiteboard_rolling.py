"""Mobile reversible double-sided office whiteboard on castered frame."""
import sand3d as s3d

STAND_GREY = ("painted_metal", "#3C424A")
RUBBER = ("rubber", "#22252A")
ALUMINIUM = ("aluminium", "#C4CCD2")
CERAMIC = ("ceramic", "#F6F8F8")


def build():
    parts = []
    with s3d.facets(8):
        for ix, cx in enumerate((-640, 640)):
            for iy, cy in enumerate((-250, 250)):
                caster = s3d.at(
                    s3d.material(s3d.cylinder(f"locking_caster_{ix}_{iy}", 60, 28), *RUBBER),
                    x=cx - 14,
                    y=cy,
                    z=30,
                    ry=90,
                )
                parts.append(caster)

    # Tubular H-stand
    for side, sx in (("left", -648), ("right", 648)):
        foot_bar = s3d.at(
            s3d.material(s3d.box(f"stand_foot_bar_{side}", 44, 560, 36), *STAND_GREY),
            x=sx,
            y=0,
            z=56,
        )
        upright = s3d.at(
            s3d.material(s3d.box(f"stand_upright_{side}", 40, 40, 1290), *STAND_GREY),
            x=sx,
            y=0,
            z=92,
        )
        parts.extend([foot_bar, upright])

    crossbar_tray = s3d.at(
        s3d.material(s3d.box("lower_crossbar_tray", 1296, 84, 32), *STAND_GREY),
        x=0,
        y=0,
        z=680,
    )
    pivot_l = s3d.at(
        s3d.material(s3d.box("pivot_axle_left", 40, 28, 28), *STAND_GREY),
        x=-614,
        y=0,
        z=1350,
    )
    pivot_r = s3d.at(
        s3d.material(s3d.box("pivot_axle_right", 40, 28, 28), *STAND_GREY),
        x=614,
        y=0,
        z=1350,
    )
    parts.extend([crossbar_tray, pivot_l, pivot_r])

    # Pivoting double-sided whiteboard (1200 x 44 x 920 centered at z=1380 -> top 1840)
    frame_top = s3d.at(
        s3d.material(s3d.box("board_frame_top", 1200, 44, 34), *ALUMINIUM),
        x=0,
        y=0,
        z=1806,
    )
    frame_bot = s3d.at(
        s3d.material(s3d.box("board_frame_bot", 1200, 44, 34), *ALUMINIUM),
        x=0,
        y=0,
        z=920,
    )
    frame_l = s3d.at(
        s3d.material(s3d.box("board_frame_left", 34, 44, 852), *ALUMINIUM),
        x=-583,
        y=0,
        z=954,
    )
    frame_r = s3d.at(
        s3d.material(s3d.box("board_frame_right", 34, 44, 852), *ALUMINIUM),
        x=583,
        y=0,
        z=954,
    )
    board_core = s3d.at(
        s3d.material(s3d.box("ceramic_dry_erase_board", 1132, 30, 852), *CERAMIC),
        x=0,
        y=0,
        z=954,
    )
    board_group = s3d.group(
        "reversible_board_group",
        frame_top,
        frame_bot,
        frame_l,
        frame_r,
        board_core,
    )

    flip_joint = s3d.joint(
        "board_flip_hinge",
        board_group,
        on=s3d.bbox(upright, "-X+Z"),
        kind="revolute",
        axis="X",
        range=(-180, 180),
    )

    return s3d.assembly("office_whiteboard_rolling", *parts, flip_joint)
