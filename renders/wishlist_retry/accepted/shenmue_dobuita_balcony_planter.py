"""Weathered cedar and slate second-story balcony planter with bracketed deck."""
import sand3d as s3d

CEDAR = ("oak", "#6E472B")
SLATE = ("rock", "#3B424C")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#3A7A38")
BLOOM = ("fabric", "#D45A7A")

W, D, H = 650, 1050, 1800


def build():
    parts = []
    # Bracketed deck floor at z=0..60
    deck = s3d.at(s3d.material(s3d.box("balcony_deck", W, D, 60), *SLATE), z=0)
    parts.append(deck)

    # Rear vertical cedar posts (z=60..1800)
    for side, sx in [("left", -290), ("right", 290)]:
        post = s3d.at(s3d.material(s3d.box(f"rear_post_{side}", 70, 70, 1740), *CEDAR), x=sx, y=480, z=60)
        parts.append(post)

    # Top and mid horizontal cedar rails across rear
    for rz in [420, 880, 1720]:
        rail = s3d.at(s3d.material(s3d.box(f"rear_rail_{rz}", 580, 44, 56), *CEDAR), y=480, z=rz)
        parts.append(rail)

    # Side cedar balustrade rails
    for side, sx in [("left", -290), ("right", 290)]:
        side_rail = s3d.at(s3d.material(s3d.box(f"side_rail_{side}", 44, 960, 56), *CEDAR), x=sx, y=-30, z=880)
        parts.append(side_rail)
        for sy in [-420, -100, 220]:
            sp = s3d.at(s3d.material(s3d.box(f"side_spindle_{side}_{sy}", 36, 36, 820), *CEDAR), x=sx, y=sy, z=60)
            parts.append(sp)

    # Front flower box planter with soil and blooming foliage
    box_outer = s3d.at(s3d.material(s3d.box("flower_box", 520, 220, 260), *CEDAR), y=-410, z=60)
    box_cut = s3d.at(s3d.box("flower_box_cut", 460, 160, 220), y=-410, z=100)
    parts.append(s3d.cut(box_outer, box_cut))

    soil = s3d.at(s3d.material(s3d.box("planter_soil", 456, 156, 140), *SOIL), y=-410, z=100)
    parts.append(soil)

    with s3d.facets(8):
        for i, fx in enumerate([-160, 0, 160]):
            stem = s3d.at(s3d.material(s3d.cylinder(f"plant_stem_{i}", 24, 180), *LEAF), x=fx, y=-410, z=240)
            bloom = s3d.at(s3d.material(s3d.sphere(f"plant_bloom_{i}", 110), *LEAF if i % 2 == 0 else BLOOM), x=fx, y=-410, z=380)
            parts.extend([stem, bloom])

    return s3d.assembly("shenmue_dobuita_balcony_planter", *parts)
