"""Rustic oak board-and-batten country ticket booth with corrugated shed roof."""
import sand3d as s3d

OAK = ("oak", "#8A5E36")
BATTEN = ("oak", "#6E4828")
STEEL = ("steel", "#7E858C")
IRON = ("steel", "#3A3F45")
GLASS = ("glass", "#B8D8E8")
BRASS = ("brass", "#D4A446")

W, D, H = 1450, 1400, 2500


def build():
    parts = []
    # Oak plank floor deck (1450 x 1400 x 120)
    deck = s3d.at(s3d.material(s3d.box("booth_floor_deck", W, D, 120), *OAK), z=0)
    parts.append(deck)

    # Vertical oak board-and-batten walls (z=120..2200)
    wall_h = 2080
    back_wall = s3d.at(s3d.material(s3d.box("booth_back_wall", W - 40, 60, wall_h), *OAK), y=640, z=120)
    left_wall = s3d.at(s3d.material(s3d.box("booth_left_wall", 60, D - 80, wall_h), *OAK), x=-665, z=120)
    right_wall = s3d.at(s3d.material(s3d.box("booth_right_wall", 60, D - 80, wall_h), *OAK), x=665, z=120)
    front_low = s3d.at(s3d.material(s3d.box("booth_front_apron", W - 120, 60, 880), *OAK), y=-640, z=120)
    front_l = s3d.at(s3d.material(s3d.box("booth_front_pier_l", 220, 60, wall_h), *OAK), x=-565, y=-640, z=120)
    front_r = s3d.at(s3d.material(s3d.box("booth_front_pier_r", 220, 60, wall_h), *OAK), x=565, y=-640, z=120)
    front_top = s3d.at(s3d.material(s3d.box("booth_front_lintel", W - 440, 60, 240), *OAK), y=-640, z=2160)
    parts.extend([back_wall, left_wall, right_wall, front_low, front_l, front_r, front_top])

    # Vertical batten strips on back wall
    for bx in (-480, -240, 0, 240, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"batten_{bx}", 40, 24, wall_h), *BATTEN), x=bx, y=676, z=120))

    # Timber counter shelf + glass window pane
    counter = s3d.at(s3d.material(s3d.box("timber_counter", W - 200, 260, 50), *BATTEN), y=-680, z=1000)
    glass = s3d.at(s3d.material(s3d.box("ticket_window_glass", 880, 16, 760), *GLASS), y=-640, z=1320)
    parts.extend([counter, glass])

    # Horseshoe bracket under counter
    bracket = s3d.at(s3d.material(s3d.box("horseshoe_bracket", 120, 120, 120), *IRON), y=-620, z=880)
    parts.append(bracket)

    # Corrugated steel shed roof (z=2200..2500)
    roof = s3d.at(s3d.material(s3d.box("corrugated_shed_roof", W, D, 60), *STEEL), z=2200)
    parts.append(roof)
    for rx in (-520, -260, 0, 260, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"roof_rib_{rx}", 30, D - 40, 40), *STEEL), x=rx, z=2260))

    # Brass ticket slot plate on front apron
    slot = s3d.at(s3d.material(s3d.box("brass_ticket_slot", 240, 24, 120), *BRASS), y=-676, z=760)
    parts.append(slot)

    return s3d.assembly("ev_ticket_booth_wood_plank_country", *parts)
