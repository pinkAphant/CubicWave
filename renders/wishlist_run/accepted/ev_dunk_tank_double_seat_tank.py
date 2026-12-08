"""Extra-wide twin-compartment dunk tank with dual hinged drop seats and targets."""
import sand3d as s3d

TANK = ("painted_metal", "#3888B8")
STEEL = ("steel", "#343A40")
PINE = ("pine", "#C89B62")
WATER = ("water", "#2A8CC4")
RED = ("painted_metal", "#D6342C")
WHITE = ("painted_metal", "#F4F6F8")

WIDTH = 2600
DEPTH = 1700
HEIGHT = 2450


def build():
    parts = []
    # Extra-wide twin-compartment tank seated at z=0
    tank_outer = s3d.at(s3d.box("double_tank_outer", WIDTH, DEPTH, 1200), z=0)
    tank_cav = s3d.at(s3d.box("double_tank_cav", WIDTH - 120, DEPTH - 120, 1100), z=120)
    tank = s3d.cut(tank_outer, tank_cav)
    parts.append(s3d.material(tank, *TANK))

    water = s3d.at(s3d.box("double_tank_water", WIDTH - 140, DEPTH - 140, 880), z=120)
    parts.append(s3d.material(water, *WATER))

    # Twin hinged pine drop seats on steel gantry
    with s3d.facets(8):
        for side, sx in [("left", -650), ("right", 650)]:
            seat = s3d.at(s3d.box(f"drop_seat_{side}", 480, 420, 44), z=1180, x=sx)
            parts.append(s3d.material(seat, *PINE))
            for sy in [-160, 160]:
                chain = s3d.at(s3d.cylinder(f"seat_chain_{side}_{sy}", 16, 1200), x=sx, y=sy, z=1220)
                parts.append(s3d.material(chain, *STEEL))

    # Twin bullseye targets on rear gantry posts
    for side, sx in [("left", -650), ("right", 650)]:
        post = s3d.at(s3d.box(f"target_post_{side}", 60, 60, 1250), x=sx, y=720, z=1200)
        parts.append(s3d.material(post, *STEEL))
        with s3d.facets(12):
            t_outer = s3d.at(s3d.cylinder(f"target_outer_{side}", 360, 36), x=sx, y=680, z=2070, rx=90)
            t_inner = s3d.at(s3d.cylinder(f"target_inner_{side}", 180, 44), x=sx, y=684, z=2160, rx=90)
            parts.append(s3d.material(t_outer, *WHITE))
            parts.append(s3d.material(t_inner, *RED))

    # Overhead steel gantry beam
    beam = s3d.at(s3d.box("gantry_beam", WIDTH, 120, 100), y=720, z=2350)
    parts.append(s3d.material(beam, *STEEL))

    return s3d.assembly("ev_dunk_tank_double_seat_tank", *parts)
