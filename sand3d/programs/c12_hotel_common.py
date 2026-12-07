"""WO-C12-023/024 chain-hotel shell, lobby and complete guest-room geometry."""
import sand3d as s3d

STONE = ("concrete", "#d2c9b8")
DARK = ("painted_metal", "#263c49")
METAL = ("aluminium", "#bac7cb")
GLASS = ("glass", "#83bfd0")
WOOD = ("walnut", "#765039")
FABRIC = ("fabric", "#4b7180")
LINEN = ("fabric", "#e8e0cf")
WHITE = ("ceramic", "#eeeae0")
LIGHT = ("light", "#ffe6ad")
ACCENT_A = ("painted_metal", "#2b7b78")
ACCENT_B = ("painted_metal", "#9a5b45")


def box(name, w, d, h, x=0, y=0, z=0, mat=STONE):
    signature = repr((name, w, d, h, x, y, z)).encode()
    suffix = __import__("hashlib").blake2s(signature, digest_size=4).hexdigest()
    return s3d.material(s3d.at(s3d.box(f"{name}_{suffix}", w, d, h), x=x, y=y, z=z), *mat)


def floor():
    return s3d.assembly("c12_hotel_floor_6x9", box("hotel_floor", 6000, 9000, 200))


def window_wall():
    parts = [box("hotel_window_left", 200, 200, 3000, x=-2900),
             box("hotel_window_right", 200, 200, 3000, x=2900),
             box("hotel_window_apron", 5600, 200, 400),
             box("hotel_window_lintel", 5600, 200, 400, z=2600),
             box("hotel_window_glass", 5600, 30, 2200, z=400, mat=GLASS)]
    for x in (-1400, 0, 1400):
        parts.append(box("hotel_window_mullion", 70, 100, 2200, x=x, z=400, mat=METAL))
    return s3d.assembly("c12_hotel_window_6x3", *parts)


def automatic_entrance():
    left = box("entry_panel_left", 1800, 200, 3000, x=-2100)
    right = box("entry_panel_right", 1800, 200, 3000, x=2100)
    lintel = box("entry_lintel", 2400, 200, 600, z=2400)
    track = box("entry_track", 6000, 300, 150, z=2400, mat=DARK)
    sensor = box("entry_sensor", 300, 100, 100, y=-150, z=2550, mat=DARK)
    leaves = []
    for side, sign in (("left", -1), ("right", 1)):
        glass = box(f"entry_glass_{side}", 1100, 30, 2180, x=sign * 600, z=100, mat=GLASS)
        stile = box(f"entry_stile_{side}", 80, 60, 2380, x=sign * 50, mat=METAL)
        outer = box(f"entry_outer_{side}", 80, 60, 2380, x=sign * 1150, mat=METAL)
        rail = box(f"entry_rail_{side}", 1180, 60, 100, x=sign * 600, z=2280, mat=METAL)
        kick = box(f"entry_kick_{side}", 1180, 60, 100, x=sign * 600, mat=METAL)
        leaves.append(s3d.group(f"entry_leaf_{side}", glass, stile, outer, rail, kick))
    s3d.joint("hotel_entry_left", leaves[0], on=s3d.bbox(left, "+X-Z"),
              kind="prismatic", axis="-X", range=(0, 1150))
    s3d.joint("hotel_entry_right", leaves[1], on=s3d.bbox(right, "-X-Z"),
              kind="prismatic", axis="X", range=(0, 1150))
    return s3d.assembly("c12_hotel_entrance_auto_6x3", left, right, lintel, track, sensor, *leaves)


def service_door():
    left = box("service_panel_left", 1000, 200, 3000, x=-1000)
    right = box("service_panel_right", 1000, 200, 3000, x=1000)
    lintel = box("service_lintel", 1000, 200, 800, z=2200)
    leaf = box("service_leaf", 980, 50, 2180, y=-25, z=10, mat=DARK)
    handle = box("service_handle", 30, 80, 180, x=370, y=-50, z=1050, mat=METAL)
    leaf = s3d.group("service_functional_leaf", leaf, handle)
    s3d.joint("hotel_service_door", leaf, on=s3d.bbox(left, "+X-Z"), axis="Z", range=(0, 95))
    return s3d.assembly("c12_hotel_service_door_3x3", left, right, lintel, leaf)


def porte_cochere():
    parts = [box("canopy_roof", 9000, 9000, 500, z=4000, mat=STONE),
             box("canopy_fascia", 9000, 300, 500, y=-4350, z=4000, mat=DARK),
             box("luggage_sidewalk", 2000, 9000, 150, x=3500)]
    for x in (-4000, 4000):
        for y in (-4000, 4000):
            parts.append(box("canopy_column", 400, 400, 3850, x=x, y=y, z=150, mat=DARK))
            parts.append(box("canopy_column_foot", 600, 600, 150, x=x, y=y, mat=METAL))
    for y in (-2500, 0, 2500):
        parts.append(box("canopy_light", 1200, 200, 50, x=2500, y=y, z=3900, mat=LIGHT))
    return s3d.assembly("c12_hotel_porte_cochere_9x9", *parts)


def fascia(identity="a"):
    accent = ACCENT_A if identity == "a" else ACCENT_B
    parts = [box("chain_fascia", 9000, 300, 900, mat=DARK)]
    if identity == "a":
        for x in (-2400, 0, 2400):
            parts += [box("identity_bar", 1200, 80, 120, x=x, y=-190, z=390, mat=accent),
                      box("identity_cap", 120, 80, 500, x=x, y=-190, z=200, mat=accent)]
    else:
        for x in (-2700, -900, 900, 2700):
            parts.append(box("identity_block", 900, 80, 450, x=x, y=-190, z=220, mat=accent))
    return s3d.assembly(f"c12_hotel_fascia_identity_{identity}_9m", *parts)


def reception():
    parts = [box("reception_body", 4800, 900, 1050, y=700, mat=WOOD),
             box("reception_counter", 5000, 1000, 100, y=700, z=1050, mat=STONE),
             box("reception_return", 900, 1800, 1050, x=1950, y=-200, mat=WOOD),
             box("luggage_store", 1800, 700, 1800, x=-1800, y=1000, mat=DARK)]
    for x in (-1200, 0, 1200):
        parts += [box("reception_terminal", 450, 100, 400, x=x, y=700, z=1150, mat=DARK),
                  box("reception_light", 600, 100, 50, x=x, y=700, z=2300, mat=LIGHT)]
    return s3d.assembly("c12_hotel_reception_6x3", *parts)


def lounge():
    parts = [box("lounge_rug", 4800, 4200, 20, mat=FABRIC),
             box("lounge_table", 1200, 800, 350, mat=WOOD)]
    for x in (-1800, 1800):
        parts += [box("lounge_sofa", 1600, 800, 450, x=x, mat=FABRIC),
                  box("lounge_sofa_back", 1600, 180, 650, x=x, y=350, z=450, mat=FABRIC)]
    for y in (-1600, 1600):
        parts += [box("lounge_chair", 800, 800, 450, y=y, mat=FABRIC),
                  box("lounge_chair_back", 800, 160, 650, y=y + (350 if y > 0 else -350), z=450, mat=FABRIC)]
    parts.append(box("lounge_light", 3000, 250, 60, z=2700, mat=LIGHT))
    return s3d.assembly("c12_hotel_lounge_6x6", *parts)


def luggage_cart():
    parts = [box("cart_base", 800, 1200, 100, z=150, mat=METAL),
             box("cart_handle_left", 50, 50, 1350, x=-350, y=550, z=250, mat=METAL),
             box("cart_handle_right", 50, 50, 1350, x=350, y=550, z=250, mat=METAL),
             box("cart_handle_top", 750, 50, 50, y=550, z=1550, mat=METAL)]
    for x in (-320, 320):
        for y in (-480, 480):
            parts.append(box("cart_wheel", 120, 120, 150, x=x, y=y, mat=DARK))
    parts.append(box("cart_luggage", 600, 700, 600, y=-100, z=250, mat=FABRIC))
    return s3d.assembly("c12_hotel_luggage_cart", *parts)


def restroom():
    left = box("restroom_left", 1050, 100, 3000, x=-975, y=-1450)
    right = box("restroom_right", 1050, 100, 3000, x=975, y=-1450)
    lintel = box("restroom_lintel", 900, 100, 900, y=-1450, z=2100)
    leaf = box("restroom_leaf", 880, 40, 2080, y=-1470, z=10, mat=WOOD)
    s3d.joint("hotel_restroom_door", leaf, on=s3d.bbox(left, "+X-Z"), axis="Z", range=(0, 95))
    parts = [left, right, lintel, leaf,
             box("hotel_toilet", 500, 650, 450, x=-800, y=600, mat=WHITE),
             box("hotel_toilet_tank", 500, 200, 700, x=-800, y=850, z=450, mat=WHITE),
             box("hotel_sink", 600, 450, 180, x=800, y=650, z=750, mat=WHITE),
             box("hotel_sink_pedestal", 250, 250, 750, x=800, y=650, mat=WHITE),
             box("hotel_restroom_light", 800, 150, 50, z=2600, mat=LIGHT)]
    return s3d.assembly("c12_hotel_restroom_3x3", *parts)


def corridor():
    # Finish-only pack: place at Z=180 so the 20 mm runner is flush with the
    # structural walking surface at Z=200; it never duplicates a floor collider.
    parts = [box("corridor_runner", 1400, 9000, 20, mat=FABRIC)]
    for y in (-3000, 0, 3000):
        parts.append(box("corridor_light", 1000, 200, 60, z=2700, mat=LIGHT))
    return s3d.assembly("c12_hotel_corridor_3x9", *parts)


def _front_entry(entry_w):
    entry_x = -1800
    left_w = entry_x - entry_w / 2 + 3000
    right_w = 3000 - (entry_x + entry_w / 2)
    left = box("room_entry_left", left_w, 100, 3000,
               x=-3000 + left_w / 2, y=-4450)
    right = box("room_entry_right", right_w, 100, 3000,
                x=entry_x + entry_w / 2 + right_w / 2, y=-4450)
    lintel = box("room_entry_lintel", entry_w, 100, 800,
                 x=entry_x, y=-4450, z=2200)
    leaf = box("room_entry_leaf", entry_w - 20, 40, 2180,
               x=entry_x, y=-4450, z=10, mat=WOOD)
    handle = box("room_entry_handle", 30, 60, 160,
                 x=entry_x + entry_w / 2 - 130, y=-4390, z=1050, mat=METAL)
    leaf = s3d.group("room_entry_functional", leaf, handle)
    s3d.joint("hotel_room_entry", leaf, on=s3d.bbox(left, "+X-Z"), axis="Z", range=(0, 95))
    return [left, right, lintel, leaf]


def _rear_window():
    # The authored 3000 mm clear width exactly matches both curtain packs.
    parts = [box("room_rear_left", 1500, 100, 3000, x=-2250, y=4450),
             box("room_rear_right", 1500, 100, 3000, x=2250, y=4450),
             box("room_window_apron", 3000, 100, 700, y=4450),
             box("room_window_lintel", 3000, 100, 400, y=4450, z=2600),
             box("room_window_glass", 3000, 30, 1900, y=4450, z=700, mat=GLASS),
             box("room_window_mullion", 70, 70, 1900, y=4450, z=700, mat=METAL)]
    return parts


def _bathroom(door_w):
    x0, x1 = 500, 2900
    door_x = 1550
    left_w = door_x - door_w / 2 - x0
    right_w = x1 - (door_x + door_w / 2)
    left = box("bathroom_left", left_w, 100, 3000,
               x=x0 + left_w / 2, y=-1450)
    right = box("bathroom_right", right_w, 100, 3000,
                x=door_x + door_w / 2 + right_w / 2, y=-1450)
    side = box("bathroom_side", 100, 2900, 3000, x=550, y=-2950)
    lintel = box("bathroom_lintel", door_w, 100, 900,
                 x=door_x, y=-1450, z=2100)
    leaf = box("bathroom_leaf", door_w - 20, 40, 2080,
               x=door_x, y=-1450, z=10, mat=WOOD)
    leaf = s3d.group("bathroom_functional", leaf,
                     box("bathroom_handle", 30, 60, 150,
                         x=door_x + door_w / 2 - 120, y=-1380, z=1000, mat=METAL))
    s3d.joint("hotel_bathroom_entry", leaf, on=s3d.bbox(left, "+X-Z"), axis="-Z", range=(0, 95))
    parts = [left, right, side, lintel, leaf,
             box("bathroom_toilet", 500, 650, 450, x=2400, y=-2000, mat=WHITE),
             box("bathroom_tank", 500, 200, 700, x=2400, y=-1750, z=450, mat=WHITE),
             box("bathroom_sink", 650, 500, 180, x=1000, y=-1900, z=750, mat=WHITE),
             box("bathroom_vanity", 650, 500, 750, x=1000, y=-1900, mat=WOOD),
             box("bathroom_shower", 1500, 1400, 40, x=1900, y=-3500, mat=WHITE),
             box("bathroom_shower_glass", 30, 1400, 2100, x=1150, y=-3500, mat=GLASS),
             box("bathroom_light", 900, 150, 50, x=1800, y=-2800, z=2700, mat=LIGHT)]
    return parts


def room(variant="standard"):
    accessible = variant == "accessible"
    adjoining = variant == "adjoining"
    entry_w = 1200 if accessible else 1000
    bath_w = 1200 if accessible else 900
    parts = _front_entry(entry_w) + _rear_window() + _bathroom(bath_w)
    if not adjoining:
        parts += [box("room_left_wall", 100, 8800, 3000, x=-2950),
                  box("room_right_wall", 100, 8800, 3000, x=2950)]
    else:
        # Both side walls have matching apertures. Two adjoining instances can
        # therefore be placed side by side without a leaf opening into a solid wall.
        for side, x, sign in (("left", -2950, -1), ("right", 2950, 1)):
            front = box(f"room_adjoining_{side}_front", 100, 4000, 3000, x=x, y=-2450)
            back = box(f"room_adjoining_{side}_back", 100, 4000, 3000, x=x, y=2450)
            lintel = box(f"room_adjoining_{side}_lintel", 100, 900, 900, x=x, z=2100)
            leaf = box(f"room_adjoining_{side}_leaf", 40, 880, 2080, x=x, z=10, mat=WOOD)
            leaf = s3d.group(f"room_adjoining_{side}_functional", leaf,
                             box(f"room_adjoining_{side}_handle", 60, 30, 150,
                                 x=x - sign * 70, y=320, z=1000, mat=METAL))
            s3d.joint(f"hotel_adjoining_{side}", leaf,
                      on=s3d.bbox(front, f"{'+X' if sign < 0 else '-X'}+Y-Z"),
                      axis="Z" if sign > 0 else "-Z", range=(0, 95))
            parts += [front, back, lintel, leaf]
    bed_x = 1000 if accessible else 1300
    parts += [box("room_bed_frame", 2000, 2200, 350, x=bed_x, y=1600, mat=WOOD),
              box("room_bed_mattress", 1900, 2100, 250, x=bed_x, y=1600, z=350, mat=LINEN),
              box("room_bed_headboard", 2000, 120, 1100, x=bed_x, y=2640, mat=WOOD),
              box("room_pillow", 800, 500, 150, x=bed_x, y=2300, z=600, mat=LINEN),
              box("room_luggage_bench", 1400, 500, 450, x=-1800, y=-2800, mat=FABRIC),
              box("room_desk", 1600, 700, 750, x=-1800, y=3000, mat=WOOD),
              box("room_desk_chair", 600, 600, 450, x=-1800, y=2200, mat=FABRIC),
              box("room_nightstand", 500, 500, 600, x=2500, y=1800, mat=WOOD),
              box("room_light", 1800, 250, 60, y=1000, z=2700, mat=LIGHT),
              box("room_entry_light", 600, 150, 50, x=-1800, y=-3000, z=2600, mat=LIGHT)]
    return s3d.assembly(f"c12_hotel_room_{variant}_6x9", *parts)
