"""Cute raised wooden engawa patio deck with stepping stone, low rail, and ceramic lantern."""
import sand3d as s3d

PLASTER = ("concrete", "#e6dcc8")
HINOKI = ("walnut", "#4a3222")
STONE = ("rock", "#7a7d80")
LANTERN_LIGHT = ("light", "#ffe499")


def build():
    parts = []
    # Main cream plaster base slab (z=0..120)
    plaster_base = s3d.at(s3d.material(s3d.box("plaster_base", 450, 2200, 120), *PLASTER), x=0, y=0, z=0)
    parts.append(plaster_base)

    # Dark hinoki raised deck planks (z=120..180)
    deck = s3d.at(s3d.material(s3d.box("hinoki_engawa_deck", 420, 2160, 60), *HINOKI), x=10, y=0, z=120)
    parts.append(deck)

    # Stepping stone on deck (z=180..230)
    with s3d.facets(8):
        stone = s3d.at(s3d.material(s3d.cylinder("stepping_stone", 260, 50), *STONE), x=10, y=-780, z=180)
        parts.append(stone)

    # Low wooden rail on -X edge (x=-225..-175, z=180..620)
    rail_top = s3d.at(s3d.material(s3d.box("low_rail_top", 50, 2160, 40), *HINOKI), x=-200, y=0, z=580)
    parts.append(rail_top)
    for i, py in enumerate((-980, -330, 330, 980)):
        post = s3d.at(s3d.material(s3d.box(f"rail_post_{i}", 40, 40, 400), *HINOKI), x=-200, y=py, z=180)
        parts.append(post)

    # Ceramic lantern on +X edge (x=175..225, z=180..720)
    lantern_base = s3d.at(s3d.material(s3d.box("lantern_base", 50, 120, 120), *HINOKI), x=200, y=780, z=180)
    lantern_glow = s3d.at(s3d.material(s3d.box("lantern_glow", 44, 90, 140), *LANTERN_LIGHT), x=200, y=780, z=300)
    lantern_cap = s3d.at(s3d.material(s3d.box("lantern_cap", 50, 120, 40), *HINOKI), x=200, y=780, z=440)
    parts.extend([lantern_base, lantern_glow, lantern_cap])

    return s3d.assembly("shenmue_yoko_cute_engawa_patio", *parts)
