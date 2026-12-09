"""Tabletop pine mini foosball box with green pitch, four chrome rods, and score pegs."""
import sand3d as s3d

PINE = ("pine", "#B48854")
GRASS = ("grass", "#387848")
CHROME = ("chrome", "#C0C8D0")
WHITE = ("plastic", "#F4F4EE")


def build():
    parts = []
    # Four corner legs seated at z=0
    with s3d.facets(6):
        for i, (lx, ly) in enumerate(((-230, -120), (230, -120), (-230, 120), (230, 120))):
            leg = s3d.at(s3d.cylinder(f"box_leg_{i}", 32, 64), x=lx, y=ly, z=0)
            parts.append(s3d.material(leg, *PINE))

    # Hollowed pine outer box (540 x 320 x 54 at z=60..114)
    outer_box = s3d.at(s3d.box("foosball_outer_box", 540, 320, 54), z=60)
    inner_cut = s3d.at(s3d.box("foosball_inner_cut", 500, 280, 44), z=70)
    parts.append(s3d.material(s3d.cut(outer_box, inner_cut), *PINE))

    # Green grass pitch floor inside box
    pitch = s3d.at(s3d.box("grass_pitch", 500, 280, 10), z=70)
    parts.append(s3d.material(pitch, *GRASS))

    # Four chrome player rods spanning across Y
    with s3d.facets(6):
        for i, rx in enumerate((-150, -50, 50, 150)):
            rod = s3d.at(s3d.cylinder(f"player_rod_{i}", 12, 320), x=rx, y=-160, z=96, rx=-90)
            parts.append(s3d.material(rod, *CHROME))

    # White score pegs on side rails
    for i, sx in enumerate((-250, 250)):
        for j, sy in enumerate((-60, 0, 60)):
            peg = s3d.at(s3d.box(f"score_peg_{i}_{j}", 16, 16, 16), x=sx, y=sy, z=102)
            parts.append(s3d.material(peg, *WHITE))

    return s3d.assembly("game_mini_foosball_box", *parts)
