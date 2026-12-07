"""Wall-mounted supermarket aisle barcode price-checker terminal."""
import sand3d as s3d

RED = ("glossy_plastic", "#C9322B")
LCD = ("light", "#4CC9F0")
DARK_GLASS = ("glass", "#202428")
LASER = ("light", "#FF2828")

WIDTH = 240
DEPTH = 160
HEIGHT = 320


def build():
    parts = []
    # Main red enclosure at z=0..320 (depth 152, leaving 8 mm for protruding trim)
    body_outer = s3d.at(
        s3d.material(s3d.box("price_kiosk_body", WIDTH, DEPTH - 12, HEIGHT), *RED),
        y=6,
        z=0,
    )
    # Recessed upper screen bay & lower scan bay
    screen_cav = s3d.at(s3d.box("screen_cavity", 184, 20, 110), y=-62, z=176)
    body = s3d.cut(body_outer, screen_cav)
    parts.append(body)

    # Glowing cyan LCD readout screen (seated against cavity back y=-52, protruding forward to y=-74)
    lcd = s3d.at(
        s3d.material(s3d.box("price_kiosk_lcd", 176, 24, 102), *LCD),
        y=-62,
        z=180,
    )
    # Angled lower dark-glass barcode scan window + glowing red laser line
    scan_glass = s3d.at(
        s3d.material(s3d.box("price_kiosk_scan_window", 160, 24, 90), *DARK_GLASS),
        y=-64,
        z=46,
    )
    laser = s3d.at(
        s3d.material(s3d.box("price_kiosk_laser_line", 136, 12, 10), *LASER),
        y=-74,
        z=86,
    )
    parts.extend([lcd, scan_glass, laser])

    return s3d.assembly("bodega_price_check_kiosk", *parts)
