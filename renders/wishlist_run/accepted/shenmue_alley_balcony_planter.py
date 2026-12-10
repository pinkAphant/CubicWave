"""Shenmue PS2-style lantern_alley balcony planter seated at z=0: lacquered mahogany (#5c241c) and warm amber glass (#e8a838) second-story wooden balcony railing with flower boxes and bracketed deck. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

MAHOGANY = ("walnut", "#5C241C")
AMBER = ("light", "#E8A838")
PINE = ("pine", "#C89B62")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#3A7A38")
BLOSSOM = ("painted_metal", "#D85A7A")

W, D, H = 1800, 650, 1050


def build():
    parts = []
    # Bracketed deck floor at z=0..120
    deck = s3d.at(s3d.box("balcony_deck", W, D, 120), z=0)
    parts.append(s3d.material(deck, *PINE))

    # Front & side railing posts + top rail at z=120..1050
    for px in (-840, -420, 0, 420, 840):
        post = s3d.at(s3d.box(f"rail_post_{px}", 60, 60, 930), x=px, y=-270, z=120)
        parts.append(s3d.material(post, *MAHOGANY))
    top_rail = s3d.at(s3d.box("top_rail", W, 70, 60), y=-270, z=990)
    parts.append(s3d.material(top_rail, *MAHOGANY))
    mid_rail = s3d.at(s3d.box("mid_rail", W - 120, 40, 40), y=-270, z=540)
    parts.append(s3d.material(mid_rail, *MAHOGANY))

    # Side return rails
    for sx in (-870, 870):
        side_rail = s3d.at(s3d.box(f"side_rail_{sx}", 60, D - 80, 60), x=sx, y=0, z=990)
        parts.append(s3d.material(side_rail, *MAHOGANY))

    # Two flower boxes with soil, leaves, and blossoms
    for bx in (-520, 520):
        box = s3d.at(s3d.box(f"flower_box_{bx}", 480, 200, 220), x=bx, y=-270, z=180)
        parts.append(s3d.material(box, *MAHOGANY))
        soil = s3d.at(s3d.box(f"soil_{bx}", 440, 160, 40), x=bx, y=-270, z=380)
        parts.append(s3d.material(soil, *SOIL))
        for lx in (-140, 0, 140):
            leaf = s3d.at(s3d.box(f"leaf_{bx}_{lx}", 100, 100, 120), x=bx + lx, y=-270, z=400)
            parts.append(s3d.material(leaf, *LEAF))
            blossom = s3d.at(s3d.box(f"blossom_{bx}_{lx}", 60, 60, 60), x=bx + lx, y=-270, z=520)
            parts.append(s3d.material(blossom, *BLOSSOM))

    # Glowing amber lantern on right post
    lantern = s3d.at(s3d.box("amber_lantern", 140, 140, 200), x=840, y=-270, z=780)
    parts.append(s3d.material(lantern, *AMBER))

    return s3d.assembly("shenmue_alley_balcony_planter", *parts)
