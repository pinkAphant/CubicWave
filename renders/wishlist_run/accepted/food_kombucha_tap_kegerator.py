"""Single-tap stainless kegerator bar dispenser with drip tray and pint glass."""
import sand3d as s3d

STEEL = ("brushed_steel", "#23262C")
CHROME = ("chrome", "#DCE2E8")
OAK = ("oak", "#9C6B3B")
AMBER = ("glass", "#E89B28")
BLACK = ("plastic", "#1E2024")


def build():
    parts = []
    # Undercounter fridge body (580 x 520 x 920)
    parts.append(s3d.at(s3d.material(s3d.box("fridge_body", 580, 520, 920), *STEEL), y=50, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("fridge_door", 540, 24, 860), *STEEL), y=-220, z=30))
    parts.append(s3d.at(s3d.material(s3d.box("door_handle", 24, 36, 220), *CHROME), x=-220, y=-240, z=560))
    # Front drip tray + chrome draft tower + oak tap handle + amber pint
    parts.append(s3d.at(s3d.material(s3d.box("drip_tray", 220, 140, 24), *CHROME), x=120, y=-240, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("draft_tower", 110, 110, 240), *CHROME), x=120, y=-180, z=920))
    parts.append(s3d.at(s3d.material(s3d.box("tap_handle", 28, 28, 120), *OAK), x=120, y=-240, z=980))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pint_glass", 84, 150), *AMBER), x=120, y=-260, z=944))
    return s3d.assembly("food_kombucha_tap_kegerator", *parts)
