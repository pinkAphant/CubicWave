"""Charcoal street-corn elote grill cart with roasted cobs."""
import sand3d as s3d

STEEL = ("steel", "#23262C")
CHARCOAL = ("rock", "#262628")
EMBER = ("light", "#FF5A1A")
CORN = ("plastic", "#FFCA3A")
MAYO = ("plastic", "#F4F2EC")
CHILI = ("plastic", "#C93224")
RUBBER = ("rubber", "#1E2024")

WHEEL_D = 180


def build():
    parts = []
    # 4 rubber wheels at z=0..180
    with s3d.facets(8):
        for wx in (-400, 400):
            for wy in (-210, 210):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"cart_wheel_{wx}_{wy}", WHEEL_D, 44), *RUBBER),
                    x=wx,
                    y=wy,
                    z=WHEEL_D // 2,
                    rx=90,
                )
                parts.append(wheel)

    # Steel tubular frame legs (z=180..740)
    for lx in (-420, 420):
        for ly in (-220, 220):
            parts.append(
                s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 36, 36, 560), *STEEL), x=lx, y=ly, z=180)
            )

    # Lower shelf + main grill body (z=740..860)
    lower_shelf = s3d.at(s3d.material(s3d.box("lower_shelf", 880, 480, 24), *STEEL), z=260)
    grill_body = s3d.at(s3d.material(s3d.box("grill_body", 920, 520, 120), *STEEL), z=740)
    parts.extend([lower_shelf, grill_body])

    # Glowing charcoal bed recessed into grill_body
    coal_bed = s3d.at(s3d.material(s3d.box("charcoal_bed", 840, 440, 24), *CHARCOAL), z=848)
    embers = s3d.at(s3d.material(s3d.box("ember_strip", 780, 380, 12), *EMBER), z=868)
    parts.extend([coal_bed, embers])

    # 6 corn cobs resting on grate bars
    with s3d.facets(8):
        for i in range(6):
            cx = -320 + i * 128
            cob = s3d.at(
                s3d.material(s3d.cylinder(f"roasted_cob_{i}", 64, 220), *CORN),
                x=cx,
                y=-110,
                z=888,
                rx=-90,
            )
            parts.append(cob)

    # Grill grate bars spanning across cob grooves
    for gy in (-140, 0, 140):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"grate_bar_{gy}", 860, 16, 12), *STEEL), y=gy, z=876)
        )

    # Mayo & chili squeeze jars on side ledge
    with s3d.facets(8):
        mayo_jar = s3d.at(s3d.material(s3d.cylinder("mayo_jar", 72, 140), *MAYO), x=360, y=160, z=860)
        chili_jar = s3d.at(s3d.material(s3d.cylinder("chili_jar", 72, 140), *CHILI), x=440, y=160, z=860)
        parts.extend([mayo_jar, chili_jar])

    return s3d.assembly("food_street_corn_elote_grill", *parts)
