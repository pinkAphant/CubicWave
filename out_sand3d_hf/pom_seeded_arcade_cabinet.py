"""Retro crimson and walnut upright arcade cabinet with recessed CRT monitor bay, joystick deck, coin door, and glowing marquee."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#961B2E")
WALNUT = ("walnut", "#58341F")
BRASS = ("brass", "#D4A348")
SCREEN = ("light", "#FF8C42")
BLACK = ("plastic", "#1E2024")

WIDTH = 640
DEPTH = 680
HEIGHT = 1720


def build():
    parts = []
    # Base plinth at z=0..60
    parts.append(
        s3d.at(
            s3d.material(s3d.box("arcade_plinth", WIDTH - 20, DEPTH - 20, 60), *BLACK),
            z=0,
        )
    )

    # Lower cabinet body with coin door detail at z=60..920
    lower_body = s3d.at(
        s3d.material(s3d.box("arcade_lower_body", WIDTH, DEPTH, 860), *CRIMSON),
        z=60,
    )
    parts.append(lower_body)
    parts.append(
        s3d.at(
            s3d.material(s3d.box("coin_door_plate", 240, 20, 320), *BLACK),
            y=-(DEPTH // 2 + 10),
            z=320,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("coin_slot_bezel", 60, 14, 80), *BRASS),
            x=-50,
            y=-(DEPTH // 2 + 24),
            z=440,
        )
    )

    # Projecting control deck at z=920..1020
    parts.append(
        s3d.at(
            s3d.material(s3d.box("control_deck", WIDTH, DEPTH + 80, 100), *WALNUT),
            y=-40,
            z=920,
        )
    )
    # Joystick shaft, ball top, and 4 arcade buttons
    with s3d.facets(8):
        parts.append(
            s3d.at(
                s3d.material(s3d.cylinder("joystick_shaft", 16, 54), *BRASS),
                x=-160,
                y=-290,
                z=1020,
            )
        )
        parts.append(
            s3d.at(
                s3d.material(s3d.sphere("joystick_ball", 44), *CRIMSON),
                x=-160,
                y=-290,
                z=1074,
            )
        )
        for i in range(4):
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"arcade_button_{i}", 32, 16), *BRASS),
                    x=40 + i * 54,
                    y=-330 + (i % 2) * 28,
                    z=1020,
                )
            )

    # Upper monitor bay built from side cheeks and rear panel (avoids enclosing CRT screen AABB)
    for sx in (-290, 290):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"monitor_cheek_{sx}", 60, DEPTH - 80, 520), *CRIMSON),
                x=sx,
                y=40,
                z=1020,
            )
        )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("monitor_back_panel", WIDTH - 120, 440, 520), *CRIMSON),
            y=120,
            z=1020,
        )
    )

    # Recessed CRT screen flush on front of monitor back panel
    parts.append(
        s3d.at(
            s3d.material(s3d.box("crt_screen_panel", WIDTH - 120, 16, 380), *SCREEN),
            y=-108,
            z=1090,
        )
    )

    # Top marquee header box at z=1540..1720
    parts.append(
        s3d.at(
            s3d.material(s3d.box("marquee_hood", WIDTH, DEPTH - 40, 180), *WALNUT),
            y=20,
            z=1540,
        )
    )
    parts.append(
        s3d.at(
            s3d.material(s3d.box("marquee_light_panel", WIDTH - 60, 16, 130), *SCREEN),
            y=-308,
            z=1565,
        )
    )

    return s3d.assembly("pom_seeded_arcade_cabinet", *parts)
