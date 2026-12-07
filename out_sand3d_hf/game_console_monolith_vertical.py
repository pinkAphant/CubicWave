"""Vertical standing 2000s monolith disc console in translucent-blue stand with disc_tray_slide."""
import sand3d as s3d

BLACK_PLASTIC = ("plastic", "#1D2025")
PORT_DARK = ("plastic", "#111317")
STAND_BLUE = ("glossy_plastic", "#2663B8")
LED_BLUE = ("light", "#2F8BFF")


def build():
    parts = []
    # Beveled translucent-blue vertical base stand at z=0 (110 x 196 x 26)
    stand = s3d.at(s3d.material(s3d.box("vertical_stand", 110, 196, 26), *STAND_BLUE), z=0)
    parts.append(stand)

    # Vertical main monolith slab (z = 26..316, h = 290)
    main_slab = s3d.at(s3d.material(s3d.box("main_vertical_slab", 48, 186, 290), *BLACK_PLASTIC), x=-16, z=26)
    parts.append(main_slab)

    # Stepped side slab (z = 26..300, h = 274)
    side_slab = s3d.at(s3d.material(s3d.box("side_stepped_slab", 36, 168, 274), *BLACK_PLASTIC), x=26, y=6, z=26)
    parts.append(side_slab)

    # Ribbed front air slats (y = -93)
    for i, sz in enumerate((56, 80, 104, 128), 1):
        slat = s3d.material(s3d.box(f"front_slat_{i}", 36, 12, 12), *BLACK_PLASTIC)
        parts.append(s3d.at(slat, x=-16, y=-94, z=sz))

    # Twin controller/memory slots + glowing blue LED badge
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_slot_1", 16, 12, 34), *PORT_DARK), x=26, y=-80, z=170))
    parts.append(s3d.at(s3d.material(s3d.box("ctrl_slot_2", 16, 12, 34), *PORT_DARK), x=26, y=-80, z=218))
    parts.append(s3d.at(s3d.material(s3d.box("led_badge", 12, 12, 14), *LED_BLUE), x=-16, y=-94, z=272))

    # Prismatic optical tray on joint `disc_tray_slide`
    tray = s3d.at(s3d.material(s3d.box("optical_disc_tray", 14, 156, 120), *PORT_DARK), x=-22, y=-18, z=176)
    parts.append(s3d.joint("disc_tray_slide", tray, on=s3d.bbox(main_slab, "-Y"), kind="prismatic", axis="Y", range=(-115, 0)))

    return s3d.assembly("game_console_monolith_vertical", *parts)
