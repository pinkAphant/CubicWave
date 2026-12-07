"""Shared structural and interior geometry for the modular C12 tower."""
import sand3d as s3d

CONCRETE = ("concrete", "#c4c2b8")
DARK = ("painted_metal", "#2d3b43")
METAL = ("aluminium", "#b9c5ca")
GLASS = ("glass", "#66a9bd")
WOOD = ("walnut", "#79583d")
FABRIC = ("fabric", "#4d7180")
LIGHT = ("light", "#fff0c5")
WHITE = ("ceramic", "#e8e8df")


def box(name, w, d, h, x=0, y=0, z=0, mat=CONCRETE):
    signature = repr((name, w, d, h, x, y, z)).encode()
    suffix = __import__("hashlib").blake2s(signature, digest_size=4).hexdigest()
    return s3d.material(s3d.at(s3d.box(f"{name}_{suffix}", w, d, h), x=x, y=y, z=z), *mat)


def floor_3():
    return s3d.assembly("c12_tower_floor_3x3", box("tower_floor", 3000, 3000, 200))


def floor_6():
    return s3d.assembly("c12_tower_floor_6x6", box("tower_floor", 6000, 6000, 200))


def floor_9():
    return s3d.assembly("c12_tower_floor_9x9", box("tower_floor", 9000, 9000, 200))


def floor_stair():
    parts = [box("stair_landing_right", 1500, 3000, 200, x=750),
             box("stair_edge_left", 300, 3000, 200, x=-1350)]
    return s3d.assembly("c12_tower_floor_stair_3x3", *parts)


def floor_void():
    parts = [box("void_front", 3000, 200, 200, y=-1400),
             box("void_back", 3000, 200, 200, y=1400),
             box("void_left", 200, 2600, 200, x=-1400),
             box("void_right", 200, 2600, 200, x=1400)]
    return s3d.assembly("c12_tower_floor_void_3x3", *parts)


def column():
    parts = [box("column_shaft", 300, 300, 2700, z=150, mat=DARK),
             box("column_foot", 600, 600, 150, mat=METAL),
             box("column_capital", 600, 600, 150, z=2700, mat=METAL)]
    return s3d.assembly("c12_tower_column_3m", *parts)


def transfer():
    parts = [box("transfer_slab", 6000, 6000, 400)]
    for x in (-2500, 0, 2500):
        parts.append(box("transfer_beam", 300, 6000, 200, x=x, z=400, mat=DARK))
    return s3d.assembly("c12_tower_transfer_6x6", *parts)


def foundation():
    parts = [box("foundation_pad", 6000, 6000, 400),
             box("foundation_plinth", 5400, 5400, 200, z=400, mat=DARK)]
    return s3d.assembly("c12_tower_foundation_6x6", *parts)


def stair():
    parts = []
    for i in range(10):
        # The first riser seats the cassette at Z=0. Upper treads are 80 mm
        # slabs at their exact 300 mm riser tops, leaving headroom below.
        parts.append(box("tower_stair_step", 1200, 300, 300 if i == 0 else 80,
                         x=-600, y=-1350 + i * 300, z=0 if i == 0 else 300 * i + 220))
    # Guardrail follows the exposed left side, outside the 1200 mm tread width.
    parts.append(box("stair_guard_post", 60, 60, 3000, x=-1250, y=-1450, mat=DARK))
    parts.append(box("stair_guard_post_top", 60, 60, 1100, x=-1250, y=1450, z=3000, mat=DARK))
    return s3d.assembly("c12_tower_stair_3x3", *parts)


def curtain():
    parts = [box("curtain_glass", 2800, 40, 2700, z=200, mat=GLASS)]
    for x in (-1450, 0, 1450):
        parts.append(box("curtain_mullion", 100, 200, 3000, x=x, mat=METAL))
    for z in (0, 1500, 2900):
        parts.append(box("curtain_rail", 3000, 200, 100, z=z, mat=METAL))
    parts.append(box("curtain_spandrel", 2800, 100, 200, z=0, mat=DARK))
    return s3d.assembly("c12_tower_curtain_3x3", *parts)


def door_wall(glass=False, name="c12_tower_service_door_3x3", joint_name="tower_service_door"):
    mat = GLASS if glass else DARK
    parts = [box("panel_left", 1000, 200, 3000, x=-1000),
             box("panel_right", 1000, 200, 3000, x=1000),
             box("lintel", 1000, 200, 800, z=2200)]
    leaf = box("door_leaf", 980, 50, 2180, y=-25, z=10, mat=mat)
    handle = box("door_handle", 30, 90, 180, x=380, y=-65, z=1050, mat=METAL)
    leaf = s3d.group("functional_door", leaf, handle)
    s3d.joint(joint_name, leaf, on=s3d.bbox(parts[0], "+X-Z"), axis="Z", range=(0, 95))
    return s3d.assembly(name, *parts, leaf)


def service_door():
    return door_wall(False)


def curtain_door():
    return door_wall(True, "c12_tower_curtain_door_3x3", "tower_lobby_door")


def setback():
    parts = [box("setback_deck", 6000, 6000, 200),
             box("setback_front", 6000, 150, 600, y=-2925, z=200),
             box("setback_back", 6000, 150, 600, y=2925, z=200),
             box("setback_left", 150, 5700, 600, x=-2925, z=200),
             box("setback_right", 150, 5700, 600, x=2925, z=200)]
    return s3d.assembly("c12_tower_setback_6x6", *parts)


def crown():
    parts = []
    for x in (-1400, 1400):
        for y in (-1400, 1400):
            parts.append(box("crown_post", 200, 200, 1500, x=x, y=y, mat=DARK))
    parts += [box("crown_front", 3000, 200, 200, y=-1400, z=1300, mat=METAL),
              box("crown_back", 3000, 200, 200, y=1400, z=1300, mat=METAL),
              box("crown_left", 200, 2600, 200, x=-1400, z=1300, mat=METAL),
              box("crown_right", 200, 2600, 200, x=1400, z=1300, mat=METAL)]
    return s3d.assembly("c12_tower_crown_3x3", *parts)


def desk(x, y, yaw=0):
    # Static desk pack: top, two legs, pedestal, task light.
    parts = [box("desk_top", 1400, 700, 60, x=x, y=y, z=720, mat=WOOD),
             box("desk_leg", 80, 620, 720, x=x - 620, y=y, mat=DARK),
             box("desk_pedestal", 350, 600, 650, x=x + 480, y=y, mat=METAL),
             box("desk_light", 300, 40, 30, x=x, y=y + 220, z=1150, mat=LIGHT)]
    chair_y = y - 650
    parts += [box("chair_seat", 500, 500, 100, x=x, y=chair_y, z=450, mat=FABRIC),
              box("chair_back", 500, 80, 600, x=x, y=chair_y + 210, z=550, mat=FABRIC),
              box("chair_pedestal", 80, 80, 450, x=x, y=chair_y, mat=DARK)]
    return parts


def open_office():
    parts = []
    for x in (-2100, 0, 2100):
        for y in (-1700, 1000):
            parts += desk(x, y)
    parts += [box("office_storage", 2400, 500, 1200, y=2600, mat=METAL),
              box("office_light", 4800, 200, 60, z=2700, mat=LIGHT)]
    return s3d.assembly("c12_tower_interior_open_office_6x6", *parts)


def partition_with_door(name, x, y, yaw=0, joint_name="office_door"):
    # A 3000 mm partition in local X, with a 900 mm clear functional door.
    parts = [box("partition_left", 1050, 100, 3000, x=x - 975, y=y),
             box("partition_right", 1050, 100, 3000, x=x + 975, y=y),
             box("partition_lintel", 900, 100, 900, x=x, y=y, z=2100)]
    leaf = box("office_door_leaf", 880, 40, 2080, x=x, y=y - 30, z=10, mat=WOOD)
    leaf = s3d.group("office_functional_door", leaf,
                     box("office_door_handle", 25, 70, 140, x=x + 330, y=y - 65, z=1000, mat=METAL))
    s3d.joint(joint_name, leaf, on=s3d.bbox(parts[0], "+X-Z"), axis="Z", range=(0, 95))
    return parts + [leaf]


def cellular_office():
    parts = []
    # Central corridor remains 1500 mm clear; each side has two furnished cells.
    for y in (-1500, 1500):
        parts += partition_with_door("cell", 0, y, joint_name=f"cell_door_{'south' if y < 0 else 'north'}")
    for x in (-2100, 2100):
        for y in (-1800, 1800):
            parts += desk(x, y)
    parts += [box("cellular_storage", 1200, 450, 1200, x=0, y=2600, mat=METAL),
              box("cellular_light", 1000, 200, 60, z=2700, mat=LIGHT)]
    return s3d.assembly("c12_tower_interior_cellular_office_6x6", *parts)


def meeting():
    parts = [box("meeting_table", 3600, 1600, 80, z=720, mat=WOOD),
             box("meeting_pedestal", 800, 800, 720, mat=DARK),
             box("meeting_display", 1800, 100, 1000, y=2700, z=1100, mat=DARK),
             box("meeting_light", 3000, 250, 60, z=2700, mat=LIGHT)]
    for x in (-1200, 0, 1200):
        for y in (-1300, 1300):
            parts += [box("meeting_chair", 500, 500, 100, x=x, y=y, z=450, mat=FABRIC),
                      box("meeting_chair_back", 500, 80, 550, x=x,
                          y=y + (210 if y > 0 else -210), z=550, mat=FABRIC)]
    return s3d.assembly("c12_tower_interior_meeting_6x6", *parts)


def lobby():
    parts = [box("lobby_reception", 3600, 800, 1050, y=1800, mat=WOOD),
             box("lobby_reception_top", 3800, 900, 80, y=1800, z=1050, mat=METAL),
             box("lobby_rug", 4000, 2500, 20, y=-800, mat=FABRIC)]
    for x in (-1500, 1500):
        parts += [box("lobby_sofa", 1400, 700, 450, x=x, y=-800, mat=FABRIC),
                  box("lobby_sofa_back", 1400, 150, 700, x=x, y=-500, z=450, mat=FABRIC)]
    parts += [box("lobby_table", 1000, 700, 350, y=-800, mat=WOOD),
              box("lobby_light", 4000, 250, 60, z=2700, mat=LIGHT)]
    return s3d.assembly("c12_tower_interior_lobby_6x6", *parts)


def restroom():
    parts = partition_with_door("restroom", 0, -1450, joint_name="restroom_door")
    parts += [box("toilet_base", 500, 650, 450, x=-800, y=600, mat=WHITE),
              box("toilet_tank", 500, 200, 700, x=-800, y=850, z=450, mat=WHITE),
              box("restroom_sink", 600, 450, 180, x=800, y=650, z=750, mat=WHITE),
              box("sink_pedestal", 250, 250, 750, x=800, y=650, mat=WHITE),
              box("restroom_light", 800, 150, 50, z=2600, mat=LIGHT)]
    return s3d.assembly("c12_tower_interior_restroom_3x3", *parts)


def utility():
    parts = partition_with_door("utility", 0, -1450, joint_name="utility_door")
    for x in (-900, 0, 900):
        parts.append(box("utility_cabinet", 700, 600, 1800, x=x, y=900, mat=METAL))
    parts += [box("utility_worktop", 2400, 600, 80, y=0, z=850, mat=WOOD),
              box("utility_light", 1200, 150, 50, z=2600, mat=LIGHT)]
    return s3d.assembly("c12_tower_interior_utility_3x3", *parts)


def mechanical():
    parts = []
    for x in (-1800, 1800):
        parts += [box("mechanical_unit", 2200, 2400, 1400, x=x, mat=METAL),
                  box("mechanical_duct", 1200, 1200, 600, x=x, z=1400, mat=DARK)]
    parts += [box("mechanical_service_walkway", 1200, 6000, 40, mat=DARK),
              box("mechanical_light", 4800, 200, 60, z=2700, mat=LIGHT)]
    return s3d.assembly("c12_tower_interior_mechanical_6x6", *parts)
