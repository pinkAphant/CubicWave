"""Retro-industrial steel box mod with brass rotary dial, status LED, and glass tank."""
import sand3d as s3d

STEEL = ("steel", "#3A3F45")
BRASS = ("brass", "#C49C42")
LED = ("light", "#FF5830")
GLASS = ("glass", "#D6EEF4")
DARK = ("plastic", "#1E2024")

WIDTH = 26
DEPTH = 50
HEIGHT = 88


def build():
    parts = []
    # Main steel box mod chassis (26 x 50 x 88)
    chassis = s3d.at(s3d.material(s3d.box("box_mod_chassis", WIDTH, DEPTH, HEIGHT), *STEEL), z=0)
    parts.append(chassis)

    # Side brass rotary wattage dial (50mm dia, protruding 24mm on +X)
    with s3d.facets(12):
        dial = s3d.at(
            s3d.material(s3d.cylinder("box_mod_wattage_dial", 50, 24), *BRASS),
            x=WIDTH // 2 - 2,
            z=44,
            ry=90,
        )
        parts.append(dial)

    # Front status LED (>= 10mm)
    parts.append(s3d.at(s3d.material(s3d.box("box_mod_status_led", 10, 10, 10), *LED), y=-DEPTH // 2 - 2, z=68))

    # Top 510 stem + glass tank + chimney cap
    with s3d.facets(8):
        stem = s3d.at(s3d.material(s3d.cylinder("box_mod_510_stem", 14, 10), *DARK), z=HEIGHT)
        tank = s3d.at(s3d.material(s3d.cylinder("box_mod_glass_tank", 24, 22), *GLASS), z=HEIGHT + 10)
        cap = s3d.at(s3d.material(s3d.cylinder("box_mod_chimney_cap", 26, 8), *BRASS), z=HEIGHT + 32)
        parts.extend([stem, tank, cap])

    return s3d.assembly("box_mod_knurled_dial", *parts)
