"""Stylized low-poly red-pipe ice-hockey goal with shelf and mesh pocket."""
import sand3d as s3d

RED_PIPE = ("painted_metal", "#C82820")
WHITE_MESH = ("fabric", "#F2F2EC")
DARK_PAD = ("rubber", "#22252A")

WIDTH = 1850
DEPTH = 1120
HEIGHT = 1250


def build():
    parts = []
    with s3d.facets(8):
        # Padded base skirt seated at z=0
        skirt = s3d.at(
            s3d.material(s3d.box("goal_base_skirt", WIDTH, 120, 120), *DARK_PAD),
            y=-500,
            z=0,
        )
        parts.append(skirt)

        # Left & right red-pipe posts (1850 mm wide)
        for side, sx in [("left", -1), ("right", 1)]:
            post = s3d.at(
                s3d.material(s3d.cylinder(f"goal_post_{side}", 64, HEIGHT), *RED_PIPE),
                x=sx * (WIDTH // 2 - 32),
                y=-500,
                z=0,
            )
            parts.append(post)

        # Top crossbar (z=1250)
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("goal_crossbar", 64, WIDTH), *RED_PIPE),
            x=WIDTH // 2,
            y=-500,
            z=HEIGHT - 32,
            ry=90,
        )
        parts.append(crossbar)

        # Top shelf bar projecting forward toward -Y
        shelf_bar = s3d.at(
            s3d.material(s3d.box("goal_shelf_bar", WIDTH - 64, 420, 48), *RED_PIPE),
            y=-710,
            z=HEIGHT - 48,
        )
        parts.append(shelf_bar)

        # Rear top bar connecting posts to back stanchions
        rear_bar = s3d.at(
            s3d.material(s3d.box("goal_rear_top_bar", WIDTH - 64, 48, 48), *RED_PIPE),
            y=560,
            z=HEIGHT - 48,
        )
        parts.append(rear_bar)

        # Back stanchion pipes
        for side, sx in [("left", -1), ("right", 1)]:
            stanchion = s3d.at(
                s3d.material(s3d.cylinder(f"goal_stanchion_{side}", 48, HEIGHT - 48), *RED_PIPE),
                x=sx * (WIDTH // 2 - 32),
                y=560,
                z=0,
            )
            parts.append(stanchion)

        # White mesh pocket (open-front box shell)
        pocket_outer = s3d.at(
            s3d.box("goal_mesh_pocket", WIDTH - 120, 1020, HEIGHT - 120),
            y=40,
            z=60,
        )
        pocket_cut = s3d.at(
            s3d.box("goal_mesh_pocket_cut", WIDTH - 180, 1020, HEIGHT - 180),
            y=-20,
            z=90,
        )
        pocket = s3d.material(s3d.cut(pocket_outer, pocket_cut), *WHITE_MESH)
        parts.append(pocket)

    return s3d.assembly("ev_court_goals_hockey_goal_net", *parts)
