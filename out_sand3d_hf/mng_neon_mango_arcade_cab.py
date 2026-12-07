"""Retro upright neon-mango arcade cabinet with recessed CRT screen, glowing marquee header, joystick deck, and coin door."""
import sand3d as s3d

W, D, H = 680, 760, 1820

MANGO = ("painted_metal", "#F5A623")
TEAL = ("painted_metal", "#1F8A8C")
CORAL = ("painted_metal", "#E5593F")
DARK = ("plastic", "#1E2026")
GLASS = ("glass", "#273A4A")
LIGHT = ("light", "#FFD15C")
CHROME = ("chrome", "#D8DEE4")


def build():
    parts = []
    # Lower cabinet pedestal with recessed coin door
    base_cab = s3d.box("arcade_lower_cabinet", W, D - 80, 880)
    coin_rec = s3d.at(s3d.box("coin_door_recess", 260, 30, 320), y=-(D - 80) // 2 + 15, z=240)
    base_cab = s3d.cut(base_cab, coin_rec)
    s3d.material(base_cab, *MANGO)
    s3d.at(base_cab, z=0)
    parts.append(base_cab)

    # Coin door panel bridging back wall (-310) to proud of front face (-346) & twin coin slots
    coin_door = s3d.at(
        s3d.material(s3d.box("coin_door_plate", 240, 42, 300), *DARK),
        y=-325, z=250,
    )
    parts.append(coin_door)
    for i, cx in enumerate((-55, 55)):
        slot = s3d.at(
            s3d.material(s3d.box(f"coin_slot_bezel_{i}", 44, 16, 70), *CORAL),
            x=cx, y=-350, z=390,
        )
        parts.append(slot)

    # Projecting control panel deck
    ctrl_deck = s3d.at(
        s3d.material(s3d.box("control_panel_deck", W, 320, 110), *TEAL),
        y=-260, z=880,
    )
    parts.append(ctrl_deck)

    # Joystick shaft + balltop + 6 arcade buttons
    with s3d.facets(10):
        stick_shaft = s3d.at(
            s3d.material(s3d.cylinder("joystick_shaft", 16, 70), *CHROME),
            x=-160, y=-280, z=990,
        )
        stick_ball = s3d.at(
            s3d.material(s3d.sphere("joystick_balltop", 48), *CORAL),
            x=-160, y=-280, z=1050,
        )
        parts.extend([stick_shaft, stick_ball])
        for i in range(6):
            bx = 20 + (i % 3) * 64
            by = -250 if i < 3 else -320
            btn = s3d.at(
                s3d.material(s3d.cylinder(f"arcade_button_{i}", 40, 18), *MANGO if i % 2 == 0 else CORAL),
                x=bx, y=by, z=990,
            )
            parts.append(btn)

    # Upper monitor housing with shallow 24mm CRT bezel recess (back at y = -196)
    upper_cab = s3d.box("arcade_upper_housing", W, 560, 740)
    crt_cav = s3d.at(s3d.box("crt_bezel_cavity", 540, 24, 440), y=-268, z=120)
    upper_cab = s3d.cut(upper_cab, crt_cav)
    s3d.material(upper_cab, *MANGO)
    s3d.at(upper_cab, y=60, z=990)
    parts.append(upper_cab)

    # CRT glass spanning from back wall (-196) to proud of front face (-226)
    crt_glass = s3d.at(
        s3d.material(s3d.box("crt_screen_glass", 510, 34, 410), *GLASS),
        y=-209, z=1125,
    )
    parts.append(crt_glass)

    # Top marquee header box + glowing light sign
    marquee_hood = s3d.at(
        s3d.material(s3d.box("marquee_hood_box", W + 16, 600, 160), *TEAL),
        y=30, z=1660,
    )
    marquee_sign = s3d.at(
        s3d.material(s3d.box("marquee_glow_sign", 620, 20, 120), *LIGHT),
        y=-275, z=1680,
    )
    parts.extend([marquee_hood, marquee_sign])

    return s3d.assembly("mng_neon_mango_arcade_cab", *parts)
