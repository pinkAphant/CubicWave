"""Cute raised wooden engawa patio deck with stepping stone, low rail, and ceramic lantern."""
import sand3d as s3d

PLASTER = ("concrete", "#E6DCC8")
HINOKI = ("walnut", "#4A3222")
STONE = ("rock", "#7A7C7E")
LANTERN = ("light", "#FFE296")


def build():
    parts = []
    # Warm cream plaster base apron seated at z=0
    plaster_apron = s3d.at(s3d.material(s3d.box("plaster_apron", 450, 2200, 120), *PLASTER), x=0, y=0, z=0)
    parts.append(plaster_apron)

    # Dark hinoki raised wooden engawa deck (z=120..240)
    deck = s3d.at(s3d.material(s3d.box("hinoki_engawa_deck", 420, 2160, 120), *HINOKI), x=15, y=0, z=120)
    parts.append(deck)

    # Stepping stone on deck
    with s3d.facets(8):
        stepping_stone = s3d.at(s3d.material(s3d.cylinder("stepping_stone", 260, 40), *STONE), x=15, y=-680, z=240)
        parts.append(stepping_stone)

    # Low wooden rail along outer edge (x=+225)
    for i, ry in enumerate((-960, -320, 320, 960)):
        post = s3d.at(s3d.material(s3d.box(f"rail_post_{i}", 40, 40, 320), *HINOKI), x=205, y=ry, z=240)
        parts.append(post)
    rail_top = s3d.at(s3d.material(s3d.box("rail_top", 44, 2160, 40), *HINOKI), x=203, y=0, z=520)
    parts.append(rail_top)

    # Ceramic lantern at rear end (y=+920)
    lantern_base = s3d.at(s3d.material(s3d.box("lantern_base", 160, 160, 80), *STONE), x=15, y=920, z=240)
    lantern_glow = s3d.at(s3d.material(s3d.box("lantern_glow", 110, 110, 140), *LANTERN), x=15, y=920, z=320)
    lantern_roof = s3d.at(s3d.material(s3d.wedge("lantern_roof", 200, 200, 90, top=40), *HINOKI), x=15, y=920, z=460)
    parts.extend([lantern_base, lantern_glow, lantern_roof])

    return s3d.assembly("shenmue_yoko_cute_engawa_patio", *parts)
