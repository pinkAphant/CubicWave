"""390x340x165 mm 1990s thermal-paper office fax machine with coiled handset."""
import sand3d as s3d

BEIGE = ("plastic", "#cfc6b2")
DARK = ("plastic", "#24262a")
SCREEN = ("glass", "#a8c8d8")
PAPER = ("plastic", "#f4f2ea")


def build():
    parts = []
    # Main wedge body (390 x 340 x 125)
    body = s3d.at(s3d.material(s3d.box("fax_body", 390, 340, 125), *BEIGE), z=0)
    parts.append(body)

    # Top document-feed tray & paper output lip
    feed_tray = s3d.at(s3d.material(s3d.box("feed_tray", 260, 120, 16), *DARK), x=0, y=100, z=125)
    paper_roll = s3d.at(s3d.material(s3d.box("paper_roll", 220, 14, 24), *PAPER), x=0, y=-168, z=105)
    parts.extend([feed_tray, paper_roll])

    # Numeric keypad & LCD screen
    lcd = s3d.at(s3d.material(s3d.box("lcd_screen", 110, 44, 12), *SCREEN), x=-80, y=-100, z=125)
    keypad = s3d.at(s3d.material(s3d.box("keypad_pad", 120, 90, 12), *DARK), x=80, y=-100, z=125)
    parts.extend([lcd, keypad])

    # Side coiled handset resting on cradle
    cradle = s3d.at(s3d.material(s3d.box("handset_cradle", 44, 180, 24), *BEIGE), x=-170, y=0, z=125)
    with s3d.facets(8):
        handset = s3d.at(s3d.material(s3d.cylinder("coiled_handset", 40, 190), *DARK), x=-170, y=-95, z=145, rx=-90)
        parts.extend([cradle, handset])

    return s3d.assembly("retro_fax_thermal_roll", *parts)
