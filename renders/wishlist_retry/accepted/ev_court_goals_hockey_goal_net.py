"""Stylized low-poly red-pipe ice-hockey goal net with shelf and mesh pocket."""
import sand3d as s3d

RED_PIPE = ("painted_metal", "#C82820")
WHITE_MESH = ("fabric", "#F2F2EE")
BLACK_PAD = ("rubber", "#22252A")


def build():
    parts = []
    # Base skirt seated at z=0 (1850 x 1120 footprint)
    parts.append(s3d.at(s3d.material(s3d.box("goal_base_skirt", 1850, 1120, 40), *BLACK_PAD), z=0))

    # Left & right side pipes (x=+/-900, y=+/-535)
    with s3d.facets(8):
        for side, sx in [("left", -900), ("right", 900)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pipe_front_{side}", 40, 1210), *RED_PIPE), x=sx, y=-535, z=40))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pipe_rear_{side}", 40, 1210), *RED_PIPE), x=sx, y=535, z=40))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pipe_side_top_{side}", 40, 1070), *RED_PIPE), x=sx, y=-535, z=1230, rx=-90))

        # Front top crossbar & rear top shelf bar
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe_front_top", 40, 1800), *RED_PIPE), x=-900, y=-535, z=1230, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pipe_rear_top", 40, 1800), *RED_PIPE), x=-900, y=535, z=1230, ry=90))

    # White mesh pocket (open-front hollow shell)
    pocket_outer = s3d.at(s3d.box("mesh_pocket_outer", 1760, 1030, 1160), x=0, y=0, z=40)
    pocket_cut = s3d.at(s3d.box("mesh_pocket_cut", 1720, 990, 1140), x=0, y=-20, z=40)
    parts.append(s3d.material(s3d.cut(pocket_outer, pocket_cut), *WHITE_MESH))

    return s3d.assembly("ev_court_goals_hockey_goal_net", *parts)
