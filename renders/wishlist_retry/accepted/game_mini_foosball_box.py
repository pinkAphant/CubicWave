"""Tabletop pine mini foosball box with green pitch, four chrome rods, and score pegs."""
import sand3d as s3d

PINE = ("pine", "#b48854")
GRASS = ("grass", "#387848")
CHROME = ("chrome", "#c0c8d0")
WHITE = ("snow", "#f4f6f8")

WIDTH = 520
DEPTH = 300
HEIGHT = 118


def build():
    parts = []
    # Hollowed pine box (520 x 300 x 96 at z=0..96)
    outer_box = s3d.box("foosball_outer_box", WIDTH, DEPTH, 96)
    inner_cut = s3d.at(s3d.box("foosball_inner_cut", WIDTH - 24, DEPTH - 24, 72), z=24)
    box_shell = s3d.cut(outer_box, inner_cut)
    parts.append(s3d.material(box_shell, *PINE))

    # Recessed green pitch (500 x 280 x 12 at z=24..36)
    pitch = s3d.at(s3d.box("foosball_pitch", WIDTH - 20, DEPTH - 20, 12), z=24)
    parts.append(s3d.material(pitch, *GRASS))

    # Four chrome player rods (d=10, len=540, z=76, y=-90..+90)
    for idx, rx in enumerate((-165, -55, 55, 165)):
        with s3d.facets(6):
            rod = s3d.at(s3d.cylinder(f"foosball_rod_{idx}", 10, WIDTH + 20), x=rx, y=DEPTH // 2 + 10, z=76, rx=90)
            parts.append(s3d.material(rod, *CHROME))

    # Four white score pegs (d=16, h=22, z=96..118)
    for idx, px in enumerate((-120, -40, 40, 120)):
        with s3d.facets(6):
            peg = s3d.at(s3d.cylinder(f"foosball_score_peg_{idx}", 16, 22), x=px, y=DEPTH // 2 - 18, z=96)
            parts.append(s3d.material(peg, *WHITE))

    return s3d.assembly("game_mini_foosball_box", *parts)
