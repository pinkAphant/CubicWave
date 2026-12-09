"""Wasteland riveted vertical steam-boiler cart with flue stack (880x1360x1580 mm)."""
import sand3d as s3d

IRON = ("steel", "#5C4030")
BOILER = ("steel", "#383C40")
BRASS = ("brass", "#C49A42")
EMBER = ("light", "#FF5A18")


def build():
    parts = []
    # Four-wheel iron wagon chassis
    for sx in (-360, 360):
        for sy in (-480, 480):
            with s3d.facets(12):
                wheel = s3d.at(s3d.cylinder("wagon_wheel", 240, 64), x=sx - 32, z=120, ry=90)
            parts.append(s3d.material(wheel, *IRON))
    deck = s3d.at(s3d.box("wagon_deck", 880, 1360, 60), z=220)
    parts.append(s3d.material(deck, *IRON))

    # Vertical riveted boiler drum + firebox grate
    with s3d.facets(18):
        boiler = s3d.at(s3d.cylinder("boiler_drum", 560, 860), z=280)
        firebox = s3d.at(s3d.box("firebox_grate", 420, 220, 260), y=-320, z=320)
        flue = s3d.at(s3d.cylinder("flue_stack", 220, 440), z=1140)
        whistle = s3d.at(s3d.cylinder("steam_whistle", 64, 120), x=220, y=-180, z=1080)
    parts.extend([
        s3d.material(boiler, *BOILER),
        s3d.material(firebox, *EMBER),
        s3d.material(flue, *BOILER),
        s3d.material(whistle, *BRASS),
    ])
    # Brass pressure gauge dial
    with s3d.facets(12):
        gauge = s3d.at(s3d.cylinder("pressure_gauge", 140, 48), y=-290, z=760, rx=90)
    parts.append(s3d.material(gauge, *BRASS))

    return s3d.assembly("generator_steam_boiler_cart", *parts)
