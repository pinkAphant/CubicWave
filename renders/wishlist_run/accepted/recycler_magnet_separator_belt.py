"""Inclined conveyor magnetic scrap separator with suspended electromagnet drum."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
RUBBER = ("rubber", "#242628")
RED = ("painted_metal", "#B82E26")
DARK = ("steel", "#2A2D32")

W, D, H = 1650, 680, 1080


def build():
    parts = []
    # Wheeled steel frame seated at z=0
    for sx in (-720, 720):
        for sy in (-240, 240):
            with s3d.facets(8):
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"caster_{sx}_{sy}", 110, 48), *DARK),
                    x=sx,
                    y=sy,
                    z=55,
                    rx=90,
                )
                parts.append(wheel)

    # Side rails & legs
    for sy in (-280, 280):
        rail = s3d.at(s3d.material(s3d.box(f"side_rail_{sy}", W, 40, 220), *STEEL), y=sy, z=100)
        parts.append(rail)
        for sx in (-720, 720):
            leg = s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 60, 60, 680), *STEEL), x=sx, y=sy, z=100)
            parts.append(leg)

    # Inclined conveyor belt deck (z=780..880)
    deck = s3d.at(s3d.material(s3d.box("conveyor_deck", W - 80, D - 80, 100), *RUBBER), z=780)
    parts.append(deck)

    # End rollers
    with s3d.facets(10):
        for rx in (-740, 740):
            roller = s3d.at(
                s3d.material(s3d.cylinder(f"end_roller_{rx}", 120, D - 60), *DARK),
                x=rx,
                y=0,
                z=830,
                rx=90,
            )
            parts.append(roller)

    # Cleats on conveyor belt
    for cx in range(-600, 601, 240):
        cleat = s3d.at(s3d.material(s3d.box(f"cleat_{cx}", 24, D - 120, 24), *DARK), x=cx, z=880)
        parts.append(cleat)

    # Suspended electromagnetic drum over discharge lip (+X)
    with s3d.facets(14):
        magnet = s3d.at(
            s3d.material(s3d.cylinder("magnet_drum", 220, 420), *RED),
            x=620,
            y=0,
            z=620,
            rx=90,
        )
        parts.append(magnet)

    # Overhead gantry frame supporting magnet drum
    gantry = s3d.at(s3d.material(s3d.box("gantry_beam", 120, D - 40, 200), *STEEL), x=620, z=880)
    parts.append(gantry)

    return s3d.assembly("recycler_magnet_separator_belt", *parts)
