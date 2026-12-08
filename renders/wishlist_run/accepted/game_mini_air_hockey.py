"""Tabletop painted_metal mini air-hockey rink seated at z=0."""
import sand3d as s3d

BLUE = ("painted_metal", "#2e588c")
WHITE = ("plastic", "#eaeef2")
RED = ("plastic", "#d6342c")


def build():
    parts = []
    # Four corner legs (z=0..64)
    with s3d.facets(6):
        for i, (lx, ly) in enumerate(((-240, -120), (240, -120), (-240, 120), (240, 120))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"leg_{i}", 28, 64), *BLUE), x=lx, y=ly, z=0))

    # Hollowed rink tub (560 x 320 x 60 at z=64..124)
    tub_outer = s3d.at(s3d.material(s3d.box("rink_tub", 560, 320, 60), *BLUE), z=64)
    tub_cut = s3d.at(s3d.box("rink_cavity", 520, 280, 44), z=76)
    parts.append(s3d.cut(tub_outer, tub_cut))

    # Perforated white deck (z=76..86)
    deck = s3d.at(s3d.material(s3d.box("rink_deck", 520, 280, 10), *WHITE), z=76)
    parts.append(deck)

    # Two pushers and red puck
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pusher_1", 48, 36), *BLUE), x=-140, y=-60, z=86))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pusher_2", 48, 36), *BLUE), x=140, y=60, z=86))
        parts.append(s3d.at(s3d.material(s3d.cylinder("puck", 56, 16), *RED), x=0, y=0, z=86))

    return s3d.assembly("game_mini_air_hockey", *parts)
