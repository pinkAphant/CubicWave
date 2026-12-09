"""Classic red-and-white striped carnival ticket booth with sliding window."""
import sand3d as s3d

WHITE = ("painted_metal", "#faf7f2")
RED = ("painted_metal", "#dc2626")
BRASS = ("brass", "#d4a446")
LIGHT = ("light", "#ffe45e")
GLASS = ("glass", "#d8eef5")

WIDTH = 1280
DEPTH = 1280
HEIGHT = 2450


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal base plinth seated at z=0
        plinth = s3d.at(
            s3d.material(s3d.cylinder("booth_plinth", 1280, 120), *WHITE),
            z=0,
        )
        parts.append(plinth)

        # 8 alternating red-and-white vertical corner posts around octagon perimeter
        for i in range(8):
            import math
            ang = math.radians(i * 45)
            px = int(round(560 * math.cos(ang)))
            py = int(round(560 * math.sin(ang)))
            mat = RED if (i % 2 == 0) else WHITE
            post = s3d.at(
                s3d.material(s3d.box(f"booth_post_{i}", 90, 90, 1980), *mat),
                x=px,
                y=py,
                z=120,
            )
            parts.append(post)

        # Lower solid skirt wall (z=120..960)
        skirt = s3d.at(
            s3d.material(s3d.cylinder("booth_skirt", 1140, 840), *WHITE),
            z=120,
        )
        parts.append(skirt)

        # Upper counter band (z=1820..2020)
        upper_band = s3d.at(
            s3d.material(s3d.cylinder("booth_upper_band", 1140, 200), *RED),
            z=1820,
        )
        parts.append(upper_band)

        # Arched brass ticket window frame on -Y front
        win_frame = s3d.at(
            s3d.material(s3d.box("ticket_window_frame", 620, 40, 620), *BRASS),
            x=0,
            y=-575,
            z=960,
        )
        win_glass = s3d.at(
            s3d.material(s3d.box("ticket_window_glass", 540, 16, 540), *GLASS),
            x=0,
            y=-590,
            z=1000,
        )
        win_pane = s3d.group("window_slide_pane", win_glass)
        parts.append(win_frame)
        parts.append(s3d.joint("window_slide", win_pane, on=s3d.bbox(win_frame, "+Y-Z"), kind="prismatic", axis="X", range=(0, 420)))

        # Countertop ledge
        counter = s3d.at(
            s3d.material(s3d.box("ticket_counter", 1280, 240, 40), *BRASS),
            x=0,
            y=-620,
            z=960,
        )
        parts.append(counter)

        # Scalloped awning roof (z=2020..2220)
        with s3d.facets(8):
            roof = s3d.at(
                s3d.material(s3d.cone("scalloped_awning_roof", 1280, 200, d2=240), *RED),
                z=2020,
            )
            parts.append(roof)

        # Marquee bulb crown (z=2220..2450)
        with s3d.facets(6):
            marquee_crown = s3d.at(
                s3d.material(s3d.cylinder("marquee_bulb_crown", 320, 230), *LIGHT),
                z=2220,
            )
            parts.append(marquee_crown)

    return s3d.assembly("fest_ticket_booth_striped", *parts)
