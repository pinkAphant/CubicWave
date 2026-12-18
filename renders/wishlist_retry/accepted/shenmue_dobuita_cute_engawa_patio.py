"""Weathered cedar and slate cute raised wooden engawa patio deck."""
import sand3d as s3d

CEDAR = ("walnut", "#6E472B")
SLATE = ("rock", "#3B424C")
PINE = ("pine", "#8C6239")
LANTERN = ("light", "#FFE296")


def build():
    parts = []
    # Main raised wooden deck (2200 x 1200 x 240)
    deck = s3d.at(s3d.material(s3d.box("engawa_deck", 2200, 1200, 240), *CEDAR), z=0)
    parts.append(deck)

    # Stepping stone slab on deck
    stone = s3d.at(s3d.material(s3d.box("engawa_stone", 420, 420, 40), *SLATE), x=-680, y=-220, z=240)
    parts.append(stone)

    # Low wooden rail along back edge
    rail = s3d.at(s3d.material(s3d.box("engawa_rail", 2120, 60, 420), *PINE), y=560, z=240)
    parts.append(rail)

    # Ceramic lantern on corner post
    with s3d.facets(8):
        post = s3d.at(s3d.material(s3d.cylinder("lantern_post", 90, 680), *CEDAR), x=920, y=420, z=240)
        lamp = s3d.at(s3d.material(s3d.sphere("lantern_glow", 180), *LANTERN), x=920, y=420, z=880)
        parts.extend([post, lamp])

    return s3d.assembly("shenmue_dobuita_cute_engawa_patio", *parts)
