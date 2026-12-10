"""Weathered cedar and slate cute raised wooden engawa patio deck."""
import sand3d as s3d

CEDAR = ("walnut", "#6E472B")
SLATE = ("rock", "#3B424C")
PINE = ("pine", "#C89B62")
LANTERN = ("light", "#FFE296")


def build():
    parts = []
    # Main raised wooden deck (2200 x 1200 x 240)
    deck = s3d.at(s3d.material(s3d.box("engawa_deck", 2200, 1200, 240), *CEDAR), z=0)
    parts.append(deck)

    # Stepping stone slab on deck
    stone = s3d.at(s3d.material(s3d.box("engawa_stone", 420, 420, 40), *SLATE), x=-680, y=-180, z=240)
    parts.append(stone)

    # Low wooden rail on +Y edge
    for rx in (-1020, 1020):
        post = s3d.at(s3d.material(s3d.box(f"rail_post_{rx}", 60, 60, 420), *PINE), x=rx, y=560, z=240)
        parts.append(post)
    rail = s3d.at(s3d.material(s3d.box("engawa_rail", 2100, 50, 50), *PINE), y=560, z=620)
    parts.append(rail)

    # Ceramic lantern on +X corner
    with s3d.facets(8):
        l_base = s3d.at(s3d.material(s3d.cylinder("lantern_base", 160, 80), *SLATE), x=880, y=380, z=240)
        l_light = s3d.at(s3d.material(s3d.cylinder("lantern_light", 120, 160), *LANTERN), x=880, y=380, z=320)
        l_cap = s3d.at(s3d.material(s3d.cone("lantern_cap", 220, 110, d2=40), *SLATE), x=880, y=380, z=480)
        parts.extend([l_base, l_light, l_cap])

    return s3d.assembly("shenmue_dobuita_cute_engawa_patio", *parts)
