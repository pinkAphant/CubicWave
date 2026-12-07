"""Campground twin-stall timber outhouse (3000x1600x2550 mm): concrete slab,
plank enclosure split by an interior partition into two enterable stalls, each
with a pine bench box and seat cutout, two real hinged pine doors with star and
crescent vent cutouts, green gable roof and twin steel vent stacks."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
PINE = ("pine", "#B08D57")
WALNUT = ("walnut", "#5E3A20")
GREEN = ("painted_metal", "#2E5D43")
STEEL = ("steel", "#8A9096")

W, D = 3000, 1600
SLAB_H = 150
WALL_T, WALL_H = 50, 2000
DOOR_W, DOOR_H = 780, 1940
STALL_X = 750  # stall centers at +-750


def _star_pts(r_out, r_in, n=5):
    pts = []
    for k in range(2 * n):
        r = r_out if k % 2 == 0 else r_in
        a = math.radians(90 + k * 180 / n)
        pts.append((r * math.cos(a), r * math.sin(a)))
    return pts


def build():
    parts = []

    slab = s3d.at(s3d.box("concrete_slab", W, D, SLAB_H), z=0)
    parts.append(s3d.material(slab, *CONCRETE))

    back = s3d.at(s3d.box("back_wall", W, WALL_T, WALL_H), y=D / 2 - WALL_T / 2, z=SLAB_H)
    parts.append(s3d.material(back, *WALNUT))
    for side, sx in [("left", -1), ("right", 1)]:
        wall = s3d.at(s3d.box(f"{side}_wall", WALL_T, D - 2 * WALL_T, WALL_H),
                      x=sx * (W / 2 - WALL_T / 2), z=SLAB_H)
        parts.append(s3d.material(wall, *WALNUT))
    partition = s3d.at(s3d.box("center_partition", WALL_T, D - 2 * WALL_T, WALL_H),
                       x=0, z=SLAB_H)
    parts.append(s3d.material(partition, *WALNUT))

    # front wall: outer jambs, center jamb pair, lintel band over both doors
    front_y = -(D / 2 - WALL_T / 2)
    jamb_lo = s3d.at(s3d.box("front_jamb_outer_left", 360, WALL_T, WALL_H),
                     x=-(W / 2 - 180), y=front_y, z=SLAB_H)
    parts.append(s3d.material(jamb_lo, *PINE))
    jamb_ro = s3d.at(s3d.box("front_jamb_outer_right", 360, WALL_T, WALL_H),
                     x=W / 2 - 180, y=front_y, z=SLAB_H)
    parts.append(s3d.material(jamb_ro, *PINE))
    jamb_c = s3d.at(s3d.box("front_jamb_center", 720, WALL_T, WALL_H),
                    x=0, y=front_y, z=SLAB_H)
    parts.append(s3d.material(jamb_c, *PINE))
    for side, sx in [("left", -1), ("right", 1)]:
        lintel = s3d.at(s3d.box(f"front_lintel_{side}", DOOR_W, WALL_T, WALL_H - DOOR_H),
                        x=sx * STALL_X, y=front_y, z=SLAB_H + DOOR_H)
        parts.append(s3d.material(lintel, *PINE))

    # two hinged pine doors: star cutout left, crescent right
    for side, sx in [("left", -1), ("right", 1)]:
        door = s3d.at(s3d.box(f"{side}_door", DOOR_W - 20, 45, DOOR_H - 20),
                      x=sx * STALL_X, y=-745, z=SLAB_H + 10)
        if side == "left":
            cutter = s3d.extrude("star_cut", s3d.poly(_star_pts(130, 55)), 160)
        else:
            cutter = s3d.cut(s3d.extrude("moon_disc", s3d.polygon(12, 230), 160),
                             s3d.at(s3d.extrude("moon_bite", s3d.polygon(12, 190), 200),
                                    x=65, z=-20))
        door = s3d.cut(door, s3d.at(cutter, rx=-90, x=sx * STALL_X, y=-805, z=1400))
        door = s3d.material(door, *PINE)
        with s3d.facets(8):
            knob = s3d.at(s3d.sphere(f"{side}_knob", 40),
                          x=sx * (STALL_X + 280), y=-775, z=SLAB_H + 1000)
        knob = s3d.material(knob, *STEEL)
        leaf = s3d.group(f"{side}_door_leaf", door, knob)
        hinge_anchor = jamb_lo if side == "left" else jamb_ro
        s3d.joint(f"{side}_door_hinge", leaf, on=s3d.bbox(hinge_anchor, "+X" if side == "left" else "-X"),
                  kind="revolute", axis="Z", range=(0, 110))
        parts.append(leaf)

    # per-stall bench boxes with recessed seat cutouts
    for side, sx in [("left", -1), ("right", 1)]:
        bench = s3d.at(s3d.box(f"{side}_bench_box", W / 2 - 2 * WALL_T - 30, 440, 440),
                       x=sx * STALL_X, y=D / 2 - WALL_T - 220, z=SLAB_H)
        with s3d.facets(10):
            seat_cut = s3d.cylinder(f"{side}_seat_cut", 280, 480)
        bench = s3d.cut(bench, s3d.at(seat_cut, x=sx * STALL_X, y=D / 2 - WALL_T - 220, z=SLAB_H - 20))
        parts.append(s3d.material(bench, *PINE))

    # green gable roof: single triangular prism, ridge along X at z=2550
    roof = s3d.at(s3d.wedge("gable_roof", D, W, 400), rz=90, z=SLAB_H + WALL_H)
    parts.append(s3d.material(roof, *GREEN))

    for side, sx in [("left", -1), ("right", 1)]:
        with s3d.facets(10):
            stack = s3d.cylinder(f"{side}_vent_stack", 110, 350)
        stack = s3d.at(stack, x=sx * STALL_X, y=D / 2 - 180, z=2200)
        parts.append(s3d.material(stack, *STEEL))

    return s3d.assembly("mon_outhouse_twin_camp", *parts)
