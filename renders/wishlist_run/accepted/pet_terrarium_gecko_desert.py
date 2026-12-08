"""Front-opening glass desert leopard-gecko terrarium with heat dome."""
import sand3d as s3d

PLASTIC = ("plastic", "#23262C")
GLASS = ("glass", "#E6F4FA")
SAND = ("sand", "#D9A86C")
ROCK = ("rock", "#9C6B4E")
CACTUS = ("leaf", "#4E8A4A")
LAMP = ("light", "#FF924C")

W, D, H = 600, 420, 420


def build():
    parts = []
    # Base floor slab (600 x 420 x 40 at z=0)
    base_floor = s3d.at(s3d.material(s3d.box("terrarium_base", W, D, 40), *PLASTIC), z=0)
    parts.append(base_floor)

    # Back wall (600 x 40 x 380 at y=+190, z=40..420)
    back_wall = s3d.at(s3d.material(s3d.box("terrarium_back_wall", W, 40, 380), *PLASTIC), y=190, z=40)
    parts.append(back_wall)

    # Left & right side walls (40 x 340 x 380 at x=+-280, y=-20, z=40..420)
    left_wall = s3d.at(s3d.material(s3d.box("terrarium_left_wall", 40, 340, 380), *PLASTIC), x=-280, y=-20, z=40)
    right_wall = s3d.at(s3d.material(s3d.box("terrarium_right_wall", 40, 340, 380), *PLASTIC), x=280, y=-20, z=40)
    parts.extend([left_wall, right_wall])

    # Top roof (600 x 420 x 40 at z=380..420)
    roof = s3d.at(s3d.material(s3d.box("terrarium_roof", W, D, 40), *PLASTIC), z=380)
    parts.append(roof)

    # Front twin glass doors (520 x 20 x 340 at y=-190, z=40..380)
    front_glass = s3d.at(s3d.material(s3d.box("front_glass_doors", 520, 20, 340), *GLASS), y=-190, z=40)
    parts.append(front_glass)

    # Interior sand floor (520 x 340 x 20 at z=40..60)
    sand_bed = s3d.at(s3d.material(s3d.box("desert_sand_bed", 520, 340, 20), *SAND), y=-20, z=40)
    parts.append(sand_bed)

    # Rock basking hide cave (180 x 160 x 120 at x=-140, y=+60, z=60..180)
    hide_cave = s3d.at(s3d.material(s3d.box("basking_hide_cave", 180, 160, 120), *ROCK), x=-140, y=60, z=60)
    parts.append(hide_cave)

    # Cactus (d=60, h=180 at x=+160, y=+80, z=60..240)
    with s3d.facets(8):
        cactus = s3d.at(s3d.material(s3d.cylinder("desert_cactus", 60, 180), *CACTUS), x=160, y=80, z=60)
        parts.append(cactus)

    # Overhead heat lamp dome (d=120, h=40 at x=0, y=0, z=340..380)
    with s3d.facets(8):
        heat_lamp = s3d.at(s3d.material(s3d.cylinder("heat_lamp_dome", 120, 40), *LAMP), x=0, y=0, z=340)
        parts.append(heat_lamp)

    return s3d.assembly("pet_terrarium_gecko_desert", *parts)
