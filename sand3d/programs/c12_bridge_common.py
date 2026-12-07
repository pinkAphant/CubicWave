"""Shared bounded modules for WO-C12-017..019; Z-up authored millimetres."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#8b8d88")
ASPHALT = ("concrete", "#24282a")
STEEL = ("brushed_steel", "#74838a")
DARK_STEEL = ("painted_metal", "#35434a")
STONE = ("concrete", "#6f746e")
TIMBER = ("walnut", "#5e4632")
PAINT = ("plastic", "#e8e4d8")


def vehicle_deck(name="c12_bridge_deck_3x6", length=6000, underside=0):
    parts = []
    for sx, side in ((-1, "left"), (1, "right")):
        parts.append(s3d.material(s3d.at(s3d.box(f"deck_stringer_{side}", 220, length, 300 - underside), x=sx * 1100, z=underside), *DARK_STEEL))
    slab = s3d.material(s3d.at(s3d.box("bridge_slab", 3000, length, 300 - underside), z=underside), *CONCRETE)
    asphalt = s3d.material(s3d.at(s3d.box("road_base", 3000, length, 60), z=300), *ASPHALT)
    crown = s3d.material(s3d.at(s3d.wedge("road_crown", 2900, length, 40, 600), z=360), *ASPHALT)
    parts.extend((slab, asphalt, crown))
    for sy, end in ((-1, "south"), (1, "north")):
        parts.append(s3d.material(s3d.at(s3d.box(f"expansion_joint_{end}", 3000, 40, 5), y=sy * (length / 2 - 30), z=395), *STEEL))
    for i, y in enumerate((-2000, 0, 2000)):
        if abs(y) + 500 <= length / 2:
            parts.append(s3d.material(s3d.at(s3d.box(f"centerline_dash_{i}", 120, 800, 4), y=y, z=396), *PAINT))
    return s3d.assembly(name, *parts)


def sidewalk(name="c12_bridge_sidewalk_750x6000", length=6000, underside=0):
    deck = s3d.material(s3d.at(s3d.box("sidewalk_walk_surface", 750, length, 400 - underside), z=underside), *CONCRETE)
    # The curb occupies only the central 4800 mm, leaving 600 mm transitions at both ends.
    curb = s3d.material(s3d.at(s3d.box("segmented_inner_curb", 150, max(0, length - 1200), 120), x=-300, z=400), *CONCRETE)
    edge = s3d.material(s3d.at(s3d.box("outer_edge_beam", 100, length, 180), x=325, z=220), *DARK_STEEL)
    return s3d.assembly(name, deck, curb, edge)


def fence(name="c12_bridge_fence_6m", length=6000):
    parts = []
    count = max(2, round(length / 1500))
    for i in range(count + 1):
        y = -length / 2 + 75 + (length - 150) * i / count
        parts.append(s3d.material(s3d.at(s3d.box(f"fence_post_{i}", 150, 100, 1200), y=y), *DARK_STEEL))
    for i, z in enumerate((350, 760, 1120)):
        parts.append(s3d.material(s3d.at(s3d.box(f"continuous_rail_{i}", 100, length, 80), z=z), *STEEL))
    return s3d.assembly(name, *parts)


def curb_transition(name="c12_bridge_curb_transition_750x1500"):
    base = s3d.material(s3d.box("transition_walk_surface", 750, 1500, 400), *CONCRETE)
    # Only the curb steps down; the 400 mm pedestrian surface remains flush throughout.
    steps = [s3d.material(s3d.at(s3d.box(f"curb_taper_{i}", 150, 500, 40 * (i + 1)), x=-300, y=-500 + i * 500, z=400), *CONCRETE) for i in range(3)]
    return s3d.assembly(name, base, *steps)


def pier_segment(name="c12_bridge_pier_3x3"):
    shaft = s3d.material(s3d.box("pier_shaft", 1400, 1400, 3000), *CONCRETE)
    collars = [s3d.material(s3d.at(s3d.box(f"stack_collar_{i}", 1600, 1600, 120), z=z), *DARK_STEEL) for i, z in enumerate((0, 2880))]
    return s3d.assembly(name, shaft, *collars)


def pile_cap(name="c12_bridge_pile_cap_6x3"):
    cap = s3d.material(s3d.box("pile_cap", 6000, 3000, 600), *CONCRETE)
    plates = [s3d.material(s3d.at(s3d.box(f"bearing_plate_{i}", 500, 500, 40), x=x, z=560), *STEEL) for i, x in enumerate((-1500, 0, 1500))]
    return s3d.assembly(name, cap, *plates)


def bearing(name="c12_bridge_bearing_750"):
    base = s3d.material(s3d.box("bearing_base", 750, 750, 60), *STEEL)
    elastomer = s3d.material(s3d.at(s3d.box("bearing_elastomer", 600, 600, 100), z=60), "rubber", "#25292a")
    top = s3d.material(s3d.at(s3d.box("bearing_top", 750, 750, 40), z=160), *STEEL)
    return s3d.assembly(name, base, elastomer, top)


def pylon_leg(name="c12_bridge_pylon_leg_3x3"):
    shaft = s3d.material(s3d.box("pylon_leg", 1200, 1200, 3000), *CONCRETE)
    mounts = []
    for i, z in enumerate((300, 2600)):
        mounts.append(s3d.material(s3d.at(s3d.box(f"pylon_mount_{i}", 1400, 1400, 160), z=z), *DARK_STEEL))
    return s3d.assembly(name, shaft, *mounts)


def pylon_brace(name="c12_bridge_pylon_brace_6x3"):
    parts = []
    for sx, side in ((-1, "left"), (1, "right")):
        for sy, end in ((-1, "south"), (1, "north")):
            parts.append(s3d.material(s3d.at(s3d.box(f"brace_column_{side}_{end}", 400, 400, 3000), x=sx * 2800, y=sy * 1300), *DARK_STEEL))
        for i, z in enumerate((0, 2760)):
            parts.append(s3d.material(s3d.at(s3d.box(f"side_beam_{side}_{i}", 400, 3000, 240), x=sx * 2800, z=z), *DARK_STEEL))
        for i, (z0, z1) in enumerate(((300, 2700), (2700, 300))):
            dy, dz = 2600, z1 - z0
            length = math.hypot(dy, dz)
            ob = s3d.box(f"cross_brace_{side}_{i}", 240, length, 240)
            parts.append(s3d.material(s3d.at(ob, x=sx * 2800, z=(z0 + z1) / 2, rx=math.degrees(math.atan2(dz, dy)), anchor="center"), *STEEL))
    return s3d.assembly(name, *parts)


def pylon_cap(name="c12_bridge_pylon_cap_6x3"):
    cap = s3d.material(s3d.box("pylon_cap", 6000, 3000, 600), *CONCRETE)
    mounts = [s3d.material(s3d.at(s3d.box(f"cable_mount_{i}", 600, 600, 200), x=x, z=600), *STEEL) for i, x in enumerate((-2100, 0, 2100))]
    return s3d.assembly(name, cap, *mounts)


def abutment(name="c12_bridge_abutment_6x3", timber=False):
    mat = TIMBER if timber else STONE
    body = s3d.material(s3d.box("bank_abutment", 6000, 3000, 2800), *mat)
    cap = s3d.material(s3d.at(s3d.box("abutment_cap", 6000, 3000, 200), z=2800), *CONCRETE)
    # Open bearing shelves are explicit geometry rather than a hidden ramp.
    shelves = [s3d.material(s3d.at(s3d.box(f"bearing_shelf_{i}", 900, 700, 120), x=x, y=-1100, z=2880), *STEEL) for i, x in enumerate((-1500, 1500))]
    return s3d.assembly(name, body, cap, *shelves)


def approach(name, length):
    parts = [vehicle_deck(f"{name}_road", length)]
    for sx, side in ((-1, "left"), (1, "right")):
        walk = sidewalk(f"{name}_walk_{side}", length)
        s3d.at(walk, x=sx * 1875, rz=180 if sx < 0 else 0)
        parts.append(walk)
    return s3d.assembly(name, *parts)
