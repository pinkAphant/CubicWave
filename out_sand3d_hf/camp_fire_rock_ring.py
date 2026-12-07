"""camp_fire_rock_ring — 1320x1320x560 mm faceted rock-ring campfire.

Recessed dark soil/ash bed ringed by 12 varied blocky 7-facet grey/brown
boulders (outer ring d=1320), a glowing orange-red ember mound, five
crisscrossed split logs pitched into a tipi stack (z=560) with charred ends
and faceted amber flame cones.
"""
import math
import random

import sand3d as s3d

SOIL = ("soil", "#4A382A")
ROCK_A = ("rock", "#7A756C")
ROCK_B = ("rock", "#8A7B66")
BARK = ("bark", "#5A4430")
CHAR = ("walnut", "#2E2018")
EMBER = ("light", "#FF7A2A")
FLAME = ("light", "#FFB03A")

PIECE_META = {
    "dynamic_root": False,
    "root_node": "ash_bed",
    "mass_kg": {"ash_bed": 90.0},
    "root_extras": {"propRole": "campfire", "socketType": "fire", "contactDots": []},
}


def build():
    rng = random.Random(13)
    parts = []

    # recessed soil/ash bed (lifted 4 mm so rock bottoms are not coplanar)
    with s3d.facets(12):
        bed = s3d.cylinder("ash_bed", 960, 65)
    parts.append(s3d.material(s3d.at(bed, z=4), *SOIL))

    # ring of 12 varied blocky boulders, outer faces on the d=1320 ring
    for i in range(12):
        a = math.radians(i * 30)
        d = (230, 190, 210)[i % 3]
        h = (260, 190, 220)[i % 3]
        rc = 660 - d / 2
        if i % 3 == 0:
            rock = s3d.chamfer(s3d.box(f"ring_rock_{i}", d, d, h), 34)
            rock = s3d.at(rock, x=rc * math.cos(a), y=rc * math.sin(a), z=0)
        else:
            with s3d.facets(7):
                rock = s3d.cylinder(f"ring_rock_{i}", d, h)
            rock = s3d.at(rock, rz=rng.uniform(0, 360),
                          x=rc * math.cos(a), y=rc * math.sin(a), z=0)
        parts.append(s3d.material(rock, *(ROCK_A if i % 2 == 0 else ROCK_B)))

    # glowing ember mound
    with s3d.facets(10):
        ember = s3d.dome("ember_mound", 420, 105)
    parts.append(s3d.material(s3d.at(ember, z=65), *EMBER))

    # five crisscrossed split logs pitched into a tipi stack, charred tips up
    for i in range(5):
        a = math.radians(i * 72 + 10)
        with s3d.facets(8):
            log = s3d.cylinder(f"tipi_log_{i}", 90, 380)
        log = s3d.at(log, rx=27, rz=math.degrees(a) + 180,
                     x=140 * math.sin(a), y=-140 * math.cos(a), z=88 + i * 4)
        parts.append(s3d.material(log, *BARK))
        with s3d.facets(8):
            tip = s3d.cylinder(f"char_tip_{i}", 80, 110)
        tip = s3d.at(tip, rx=27, rz=math.degrees(a) + 180,
                     x=-32 * math.sin(a), y=32 * math.cos(a), z=426 + i * 4)
        parts.append(s3d.material(tip, *CHAR))

    # faceted amber flame cones rising from the embers
    for i, (fx, fy, fd, fh, fz) in enumerate(((0, 0, 160, 220, 166), (90, 40, 100, 150, 152), (-80, -50, 90, 130, 154))):
        with s3d.facets(7):
            flame = s3d.cone(f"flame_{i}", fd, fh)
        parts.append(s3d.material(s3d.at(flame, x=fx, y=fy, z=fz), *FLAME))

    return s3d.assembly("camp_fire_rock_ring", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/camp_fire_rock_ring.glb")
