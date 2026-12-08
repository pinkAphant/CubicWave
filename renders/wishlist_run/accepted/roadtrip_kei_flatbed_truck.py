"""Kei flatbed truck with snub-nose cab, drop-side bed, headache rack, and hinged tailgate."""
import sand3d as s3d

CREAM = ("painted_metal", "#eae6dc")
STEEL = ("steel", "#b8bec4")
GLASS = ("glass", "#d8eef4")
RUBBER = ("rubber", "#1e2024")
DARK = ("painted_metal", "#23262a")

WHEEL_D = 520
AXLE_Y = (-1020, 980)


def _wheel(name, x, y):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(name, WHEEL_D, 180), *RUBBER),
                      x=x - 90, y=y, z=WHEEL_D // 2, ry=90)
        hub = s3d.at(s3d.material(s3d.cylinder(f"{name}_hub", 260, 200), *STEEL),
                     x=x - 100, y=y, z=WHEEL_D // 2, ry=90)
    return [tire, hub]


def build():
    parts = []
    chassis = s3d.at(s3d.material(s3d.box("truck_chassis", 1240, 3200, 120), *DARK), z=220)
    parts.append(chassis)
    for sx in (-1, 1):
        for wy in AXLE_Y:
            parts.extend(_wheel(f"wheel_{sx}_{wy}", sx * 650, wy))

    # Snub-nose cab (y=-1620..-420)
    cab = s3d.at(s3d.material(s3d.box("cab_body", 1360, 1200, 820), *CREAM), y=-1020, z=340)
    roof = s3d.at(s3d.material(s3d.box("cab_roof", 1320, 1120, 600), *CREAM), y=-980, z=1160)
    parts += [cab, roof]
    windshield = s3d.at(s3d.material(s3d.box("windshield", 1180, 40, 480), *GLASS), y=-1545, z=1220)
    parts.append(windshield)
    for sx in (-1, 1):
        side_glass = s3d.at(s3d.material(s3d.box(f"side_glass_{sx}", 40, 700, 420), *GLASS),
                            x=sx * 665, y=-980, z=1240)
        parts.append(side_glass)
    # Front bumper + headlights
    bumper = s3d.at(s3d.material(s3d.box("front_bumper", 1400, 120, 160), *DARK), y=-1630, z=300)
    parts.append(bumper)
    for sx in (-1, 1):
        hl = s3d.at(s3d.material(s3d.box(f"headlight_{sx}", 200, 60, 140), *GLASS),
                    x=sx * 480, y=-1625, z=700)
        parts.append(hl)

    # Drop-side cargo bed (y=-420..1620)
    bed_floor = s3d.at(s3d.material(s3d.box("bed_floor", 1400, 2040, 60), *STEEL), y=600, z=340)
    parts.append(bed_floor)
    for sx in (-1, 1):
        side = s3d.at(s3d.material(s3d.box(f"bed_side_{sx}", 40, 2040, 420), *STEEL),
                      x=sx * 680, y=600, z=400)
        parts.append(side)
    front_wall = s3d.at(s3d.material(s3d.box("bed_front_wall", 1400, 40, 420), *STEEL), y=-400, z=400)
    parts.append(front_wall)

    # Hinged tailgate
    tailgate = s3d.at(s3d.material(s3d.box("tailgate", 1320, 40, 400), *STEEL), y=1600, z=400)
    s3d.joint("tailgate_hinge", tailgate, on=s3d.bbox(front_wall, "+Y-Z"),
              kind="revolute", axis="X", range=(0, 90))
    parts.append(tailgate)

    # Cab headache rack
    for sx in (-1, 1):
        post = s3d.at(s3d.material(s3d.box(f"rack_post_{sx}", 50, 50, 700), *DARK),
                      x=sx * 600, y=-380, z=400)
        parts.append(post)
    rack_bar = s3d.at(s3d.material(s3d.box("rack_bar", 1250, 50, 60), *DARK), y=-380, z=1040)
    parts.append(rack_bar)
    return s3d.assembly("roadtrip_kei_flatbed_truck", *parts)
