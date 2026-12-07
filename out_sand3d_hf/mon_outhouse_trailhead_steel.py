"""Forest-service corrugated steel and concrete vault privy (1600x1800x2580 mm):
beveled concrete slab, ribbed olive metal walls with real front doorway, hinged
steel door with push plate and louvered vent slots, interior bench riser with
plastic seat ring, sloped steel roof, rear black vent stack."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9A94")
OLIVE = ("painted_metal", "#55613A")
STEEL = ("steel", "#8A9096")
BLACK = ("steel", "#26282B")
PLASTIC = ("plastic", "#2E2E33")

W, D = 1600, 1800
SLAB_H = 160
WALL_T, WALL_H = 60, 2000
DOOR_W, DOOR_H = 860, 1960


def build():
    parts = []

    slab = s3d.at(s3d.chamfer(s3d.box("concrete_slab", W, D, SLAB_H), 24), z=0)
    parts.append(s3d.material(slab, *CONCRETE))

    back = s3d.at(s3d.box("back_wall", W, WALL_T, WALL_H), y=D / 2 - WALL_T / 2, z=SLAB_H)
    parts.append(s3d.material(back, *OLIVE))
    for side, sx in [("left", -1), ("right", 1)]:
        wall = s3d.at(s3d.box(f"{side}_wall", WALL_T, D - 2 * WALL_T, WALL_H),
                      x=sx * (W / 2 - WALL_T / 2 - 15), z=SLAB_H)
        parts.append(s3d.material(wall, *OLIVE))
        # corrugated ribs joined into one trim mesh per side
        ribs = [s3d.at(s3d.box(f"{side}_rib_{j}", 30, 80, WALL_H - 20),
                       x=sx * (W / 2 - 15), y=-630 + j * 420, z=SLAB_H + 10)
                for j in range(4)]
        rib_mesh = s3d.join(ribs[0], *ribs[1:])
        parts.append(s3d.material(rib_mesh, *OLIVE))

    jamb_w = (W - DOOR_W) // 2
    front_y = -(D / 2 - WALL_T / 2)
    jamb_l = s3d.at(s3d.box("front_jamb_left", jamb_w, WALL_T, WALL_H),
                    x=-(W / 2 - jamb_w / 2), y=front_y, z=SLAB_H)
    parts.append(s3d.material(jamb_l, *OLIVE))
    jamb_r = s3d.at(s3d.box("front_jamb_right", jamb_w, WALL_T, WALL_H),
                    x=W / 2 - jamb_w / 2, y=front_y, z=SLAB_H)
    parts.append(s3d.material(jamb_r, *OLIVE))
    lintel = s3d.at(s3d.box("front_lintel", DOOR_W, WALL_T, WALL_H - DOOR_H),
                    x=0, y=front_y, z=SLAB_H + DOOR_H)
    parts.append(s3d.material(lintel, *OLIVE))

    # hinged heavy steel door with louvered vent slots and push plate
    door = s3d.at(s3d.box("privy_door", DOOR_W - 20, 50, DOOR_H - 20),
                  x=0, y=-855, z=SLAB_H + 10)
    for j in range(3):
        door = s3d.cut(door, s3d.at(s3d.box(f"louver_cut_{j}", 320, 90, 30),
                                    x=0, y=-855, z=SLAB_H + 1520 + j * 110))
    door = s3d.material(door, *STEEL)
    plate = s3d.at(s3d.box("push_plate", 120, 16, 320),
                   x=DOOR_W / 2 - 110, y=-888, z=SLAB_H + 900)
    plate = s3d.material(plate, *STEEL)
    door_leaf = s3d.group("privy_door_leaf", door, plate)
    s3d.joint("privy_door_hinge", door_leaf, on=s3d.bbox(jamb_l, "+X"),
              kind="revolute", axis="Z", range=(0, 105))

    # interior bench riser with dark plastic seat ring
    riser = s3d.at(s3d.box("bench_riser", W - 2 * WALL_T - 40, 520, 420),
                   y=D / 2 - WALL_T - 260, z=SLAB_H)
    riser = s3d.hole(riser, 300, on=(0, D / 2 - WALL_T - 260), depth=420)
    riser = s3d.material(riser, *CONCRETE)
    parts.append(riser)
    with s3d.facets(12):
        ring = s3d.tube("seat_ring", 380, 290, 40)
    ring = s3d.at(ring, y=D / 2 - WALL_T - 260, z=SLAB_H + 420)
    parts.append(s3d.material(ring, *PLASTIC))

    # gable steel roof, ridge along X, peak at 2360
    roof = s3d.at(s3d.wedge("steel_roof", D, W, 200), rz=90, z=SLAB_H + WALL_H)
    parts.append(s3d.material(roof, *STEEL))

    with s3d.facets(10):
        stack = s3d.cylinder("vent_stack", 130, 360)
    stack = s3d.at(stack, x=-350, y=D / 2 - 200, z=2170)
    parts.append(s3d.material(stack, *BLACK))
    with s3d.facets(10):
        stack_cap = s3d.cone("vent_stack_cap", 200, 50, d2=30)
    stack_cap = s3d.at(stack_cap, x=-350, y=D / 2 - 200, z=2530)
    parts.append(s3d.material(stack_cap, *BLACK))

    return s3d.assembly("mon_outhouse_trailhead_steel", *parts, door_leaf)
