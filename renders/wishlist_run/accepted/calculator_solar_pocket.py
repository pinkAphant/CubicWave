"""Classic solar pocket scientific calculator with 24 tactile keys."""
import sand3d as s3d

WIDTH = 78
DEPTH = 128
HEIGHT = 14
BODY_H = 10

PLASTIC = ("plastic", "#32363E")
LCD = ("light", "#9AB48C")
SOLAR = ("glass", "#242830")
KEY_DARK = ("plastic", "#22252B")
KEY_ACC = ("plastic", "#5A6270")


def build():
    parts = []
    body = s3d.at(s3d.material(s3d.box("calculator_body", WIDTH, DEPTH, BODY_H), *PLASTIC), z=0)
    parts.append(body)

    # Angled top bezel (z=10..14)
    bezel = s3d.at(s3d.material(s3d.box("top_bezel", WIDTH - 4, DEPTH - 4, 4), *PLASTIC), z=10)
    parts.append(bezel)

    # LCD display window
    lcd = s3d.at(s3d.material(s3d.box("lcd_display", 62, 22, 2), *LCD), y=38, z=12)
    parts.append(lcd)

    # Solar strip
    solar = s3d.at(s3d.material(s3d.box("solar_strip", 24, 10, 2), *SOLAR), x=18, y=58, z=12)
    parts.append(solar)

    # 24 tactile keys (4 cols x 6 rows)
    with s3d.facets(4):
        for r in range(6):
            for c in range(4):
                kx = -24 + c * 16
                ky = 12 - r * 16
                mat = KEY_ACC if (r == 0 and c == 3) else KEY_DARK
                key = s3d.at(s3d.material(s3d.cylinder(f"key_{r}_{c}", 10, 2), *mat), x=kx, y=ky, z=12)
                parts.append(key)

    return s3d.assembly("calculator_solar_pocket", *parts)
