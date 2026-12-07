"""C12 3000x3000x100 mm compact square single-lane cobble connector road tile seated at z=0: 100 mm flush/gently crowned `concrete` (#585754) bed with grid-staggered chamfered `rock` (#716e68, #807b73) cobble strips snapping cleanly onto 3 m alleys and courtyards."""
import math

import sand3d as s3d

W, D, H = 3000, 3000, 100

CONCRETE = ("concrete", "#585754")
COBBLE_DARK = ("concrete", "#716e68")
COBBLE_LIGHT = ("concrete", "#807b73")

PIECE_META = {"no_collider": ["cobble_strip_0", "cobble_strip_0_0", "cobble_strip_0_1", "cobble_strip_0_2", "cobble_strip_0_3", "cobble_strip_0_4"]}


def build():
    road_bed = s3d.material(s3d.at(s3d.box("road_bed", W, D, 40), z=0), *CONCRETE)
    road_bed = s3d.chamfer(road_bed, 6, "top side")
    road_bed = s3d.material(road_bed, *CONCRETE)

    strips = []
    for i in range(10):
        for j in range(10):
            sx = -1150 + i * 250
            sy = -1150 + j * 250
            if (i + j) % 2 == 0:
                if i % 2 == 0:
                    strip = s3d.material(s3d.at(s3d.box("cobble_strip_0", 220, 220, 60), x=sx, y=sy, z=40), *COBBLE_DARK)
                else:
                    strip = s3d.material(s3d.at(s3d.box("cobble_strip_0", 220, 220, 60), x=sx, y=sy, z=40), *COBBLE_LIGHT)
            else:
                if i % 2 == 0:
                    strip = s3d.material(s3d.at(s3d.box("cobble_strip_0", 220, 220, 60), x=sx, y=sy, z=40), *COBBLE_LIGHT)
                else:
                    strip = s3d.material(s3d.at(s3d.box("cobble_strip_0", 220, 220, 60), x=sx, y=sy, z=40), *COBBLE_DARK)
            strips.append(strip)

    return s3d.assembly("c12_cobble_road_straight_3x3", road_bed, *strips)
