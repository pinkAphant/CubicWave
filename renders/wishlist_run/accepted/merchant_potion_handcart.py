"""Two-wheeled oak potion peddler handcart with glowing glass bottles and red awning."""
import sand3d as s3d

OAK = ("oak", "#6E482C")
GLASS = ("glass", "#D8F2F8")
FABRIC = ("fabric", "#C82838")
IRON = ("steel", "#3A3F45")
POTION_COLORS = [
    ("light", "#FF4268"),
    ("light", "#42FF88"),
    ("light", "#4288FF"),
    ("light", "#FFCC42"),
]

WIDTH = 980
DEPTH = 1520
HEIGHT = 1340


def build():
    parts = []
    # Two large spoked wooden wheels at z=0 (rx=90 centers Z at 0, so translate z=240)
    with s3d.facets(8):
        for side, wx in [("left", -420), ("right", 420)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"cart_wheel_{side}", 480, 56), *OAK),
                x=wx,
                y=220,
                z=240,
                rx=90,
            )
            hub = s3d.at(
                s3d.material(s3d.cylinder(f"wheel_hub_{side}", 120, 80), *IRON),
                x=wx - 12 if wx < 0 else wx - 68,
                y=220,
                z=240,
                rx=90,
            )
            parts.extend([wheel, hub])

    # Cart chassis & handles (y=-760..+760)
    chassis = s3d.at(s3d.material(s3d.box("cart_chassis", 760, 1400, 60), *OAK), z=240)
    handle_l = s3d.at(s3d.material(s3d.box("push_handle_l", 44, 320, 44), *OAK), x=-320, y=-560, z=760)
    handle_r = s3d.at(s3d.material(s3d.box("push_handle_r", 44, 320, 44), *OAK), x=320, y=-560, z=760)
    strut_l = s3d.at(s3d.material(s3d.box("handle_strut_l", 40, 40, 520), *OAK), x=-320, y=-440, z=280)
    strut_r = s3d.at(s3d.material(s3d.box("handle_strut_r", 40, 40, 520), *OAK), x=320, y=-440, z=280)
    parts.extend([chassis, handle_l, handle_r, strut_l, strut_r])

    # Tiered bottle racks (lower shelf z=300..680, upper shelf z=680..1060)
    shelf_low = s3d.at(s3d.material(s3d.box("rack_shelf_low", 720, 1180, 36), *OAK), z=300)
    shelf_high = s3d.at(s3d.material(s3d.box("rack_shelf_high", 680, 1120, 36), *OAK), z=680)
    back_wall = s3d.at(s3d.material(s3d.box("rack_back_wall", 720, 40, 760), *OAK), y=570, z=300)
    parts.extend([shelf_low, shelf_high, back_wall])

    # Twelve glowing glass potion bottles (6 on lower shelf, 6 on upper shelf)
    with s3d.facets(6):
        for i in range(6):
            bx = -260 + i * 104
            mat = POTION_COLORS[i % len(POTION_COLORS)]
            bottle_low = s3d.at(
                s3d.material(s3d.cylinder(f"potion_low_{i}", 72, 180), *GLASS),
                x=bx,
                y=-120,
                z=336,
            )
            liquid_low = s3d.at(
                s3d.material(s3d.cylinder(f"potion_liquid_low_{i}", 56, 120), *mat),
                x=bx,
                y=-120,
                z=346,
            )
            bottle_high = s3d.at(
                s3d.material(s3d.cylinder(f"potion_high_{i}", 72, 180), *GLASS),
                x=bx,
                y=60,
                z=716,
            )
            liquid_high = s3d.at(
                s3d.material(s3d.cylinder(f"potion_liquid_high_{i}", 56, 120), *mat),
                x=bx,
                y=60,
                z=726,
            )
            parts.extend([bottle_low, liquid_low, bottle_high, liquid_high])

    # Canopy awning posts & red fabric awning roof (z=1060..1340)
    for side, px in [("left", -340), ("right", 340)]:
        post = s3d.at(s3d.material(s3d.box(f"awning_post_{side}", 44, 44, 820), *OAK), x=px, y=480, z=300)
        parts.append(post)

    awning_roof = s3d.at(s3d.material(s3d.box("awning_roof", 980, 1360, 40), *FABRIC), z=1120)
    awning_valance = s3d.at(s3d.material(s3d.box("awning_valance", 960, 36, 120), *FABRIC), y=-662, z=1020)
    parts.extend([awning_roof, awning_valance])

    return s3d.assembly("merchant_potion_handcart", *parts)
