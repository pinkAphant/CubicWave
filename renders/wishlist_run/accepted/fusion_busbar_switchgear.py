"""Industrial high-ampere knife-switchgear cabinet with copper busbars."""
import sand3d as s3d

STEEL = ("painted_metal", "#5C646C")
COPPER = ("copper", "#C67B48")
CERAMIC = ("ceramic", "#EAE4D8")
RED = ("painted_metal", "#B82E26")

WIDTH = 980
DEPTH = 640
HEIGHT = 1950


def build():
    parts = []
    # Open-front steel enclosure (980 x 640 x 1950)
    back_wall = s3d.at(
        s3d.material(s3d.box("switchgear_back_wall", WIDTH, 40, HEIGHT), *STEEL),
        y=DEPTH // 2 - 20,
        z=0,
    )
    left_wall = s3d.at(
        s3d.material(s3d.box("switchgear_left_wall", 40, DEPTH - 40, HEIGHT), *STEEL),
        x=-(WIDTH // 2 - 20),
        y=-20,
        z=0,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("switchgear_right_wall", 40, DEPTH - 40, HEIGHT), *STEEL),
        x=WIDTH // 2 - 20,
        y=-20,
        z=0,
    )
    top_cap = s3d.at(
        s3d.material(s3d.box("switchgear_top_cap", WIDTH - 80, DEPTH - 40, 40), *STEEL),
        y=-20,
        z=HEIGHT - 40,
    )
    bottom_plate = s3d.at(
        s3d.material(s3d.box("switchgear_bottom_plate", WIDTH - 80, DEPTH - 40, 40), *STEEL),
        y=-20,
        z=0,
    )
    parts.extend([back_wall, left_wall, right_wall, top_cap, bottom_plate])

    # Three vertical copper busbars on ceramic standoffs
    with s3d.facets(12):
        for i, bx in enumerate((-260, 0, 260)):
            standoff = s3d.at(
                s3d.material(s3d.cylinder(f"ceramic_standoff_{i}", 64, 120), *CERAMIC),
                x=bx,
                y=220,
                z=40,
            )
            busbar = s3d.at(
                s3d.material(s3d.box(f"copper_busbar_{i}", 48, 24, 1680), *COPPER),
                x=bx,
                y=220,
                z=160,
            )
            parts.extend([standoff, busbar])

        # External red breaker throw lever
        lever_mount = s3d.at(
            s3d.material(s3d.box("breaker_lever_mount", 140, 60, 220), *STEEL),
            x=0,
            y=-260,
            z=860,
        )
        lever_arm = s3d.at(
            s3d.material(s3d.cylinder("breaker_throw_lever", 36, 260), *RED),
            x=0,
            y=-290,
            z=970,
            rx=-25,
        )
        parts.extend([lever_mount, lever_arm])

    return s3d.assembly("fusion_busbar_switchgear", *parts)
