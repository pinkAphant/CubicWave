"""Slide-lid oak dominoes box half-open revealing stacked double-six tiles."""
import sand3d as s3d

OAK = ("oak", "#946A42")
IVORY = ("plastic", "#F2EEE4")
EBONY = ("plastic", "#222428")


def build():
    parts = []
    # Box outer dims: 196 x 78 x 56 mm (walls 10 mm thick, floor 10 mm)
    floor = s3d.at(s3d.material(s3d.box("box_floor", 196, 78, 10), *OAK), z=0)
    wall_l = s3d.at(s3d.material(s3d.box("box_wall_left", 10, 78, 46), *OAK), x=-93, z=10)
    wall_r = s3d.at(s3d.material(s3d.box("box_wall_right", 10, 78, 46), *OAK), x=93, z=10)
    wall_b = s3d.at(s3d.material(s3d.box("box_wall_back", 176, 10, 46), *OAK), y=34, z=10)
    parts.extend([floor, wall_l, wall_r, wall_b])

    # Half-open sliding oak lid seated on top of back wall at z=46
    lid = s3d.at(s3d.material(s3d.box("sliding_oak_lid", 196, 78, 10), *OAK), y=12, z=46)
    parts.append(lid)

    # Stacked ivory double-six domino tiles inside
    with s3d.facets(6):
        for i in range(4):
            tile = s3d.at(
                s3d.material(s3d.box(f"domino_tile_{i}", 44, 22, 10), *IVORY),
                x=-48 + i * 32,
                y=-12,
                z=10,
            )
            pip = s3d.at(
                s3d.material(s3d.cylinder(f"domino_pip_{i}", 8, 10), *EBONY),
                x=-48 + i * 32,
                y=-12,
                z=10,
            )
            parts.extend([tile, pip])

    return s3d.assembly("dominoes_wood_box", *parts)
