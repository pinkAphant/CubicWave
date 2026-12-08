"""Compact arcade air-hockey table with splayed legs, red rails, and score arch."""
import sand3d as s3d

WHITE = ("plastic", "#e4e2da")
RED = ("painted_metal", "#c43228")
BLUE = ("painted_metal", "#22387a")
AMBER = ("light", "#ffaa22")
DARK = ("painted_metal", "#181c22")

WIDTH = 1050
DEPTH = 620
HEIGHT = 780


def build():
    parts = []
    # Four splayed steel legs seated at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 48, 48, 620), *BLUE),
                x=sx * 460,
                y=sy * 240,
                z=0,
            )
            parts.append(leg)

    # White playfield cabinet (z=620..720)
    cabinet = s3d.at(
        s3d.material(s3d.box("playfield_cabinet", WIDTH, DEPTH, 100), *WHITE),
        z=620,
    )
    parts.append(cabinet)

    # Red perimeter rails (z=720..750)
    rail_front = s3d.at(s3d.material(s3d.box("rail_front", WIDTH, 36, 30), *RED), y=-292, z=720)
    rail_back = s3d.at(s3d.material(s3d.box("rail_back", WIDTH, 36, 30), *RED), y=292, z=720)
    rail_left = s3d.at(s3d.material(s3d.box("rail_left", 36, DEPTH - 72, 30), *RED), x=-507, z=720)
    rail_right = s3d.at(s3d.material(s3d.box("rail_right", 36, DEPTH - 72, 30), *RED), x=507, z=720)
    parts.extend([rail_front, rail_back, rail_left, rail_right])

    # End goal slots (dark recessed boxes at -Y and +Y ends)
    for sy, tag in ((-1, "front"), (1, "back")):
        goal = s3d.at(
            s3d.material(s3d.box(f"goal_slot_{tag}", 260, 24, 24), *DARK),
            y=sy * 296,
            z=658,
        )
        parts.append(goal)

    # Overhead digital score arch (z=750..780)
    arch_post_l = s3d.at(s3d.material(s3d.box("score_arch_post_l", 36, 48, 30), *BLUE), x=-320, z=750)
    arch_post_r = s3d.at(s3d.material(s3d.box("score_arch_post_r", 36, 48, 30), *BLUE), x=320, z=750)
    arch_beam = s3d.at(s3d.material(s3d.box("score_arch_beam", 676, 48, 30), *BLUE), z=750)
    score_display = s3d.at(s3d.material(s3d.box("score_display", 240, 24, 24), *AMBER), z=756)
    parts.extend([arch_post_l, arch_post_r, arch_beam, score_display])

    return s3d.assembly("arcade_mini_air_hockey", *parts)
