"""Aged pine and mossy stone second-story balcony railing with flower boxes."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
STONE = ("rock", "#5C6B57")
MOSS = ("moss", "#4A6B3C")
BARK = ("bark", "#5A3E26")
BLOSSOM = ("leaf", "#E8A6B8")


def build():
    parts = []
    # Bracketed deck floor at z=0..60
    deck = s3d.at(s3d.material(s3d.box("balcony_deck", 650, 1800, 60), *PINE), x=0, y=0, z=0)
    parts.append(deck)

    # Stone balustrade posts along +X edge (x=280)
    for py in (-820, -410, 0, 410, 820):
        post = s3d.at(s3d.material(s3d.box(f"stone_post_{py}", 80, 80, 820), *STONE), x=280, y=py, z=60)
        parts.append(post)

    # Top pine handrail along +X edge
    handrail = s3d.at(s3d.material(s3d.box("pine_handrail", 90, 1800, 50), *PINE), x=280, y=0, z=880)
    parts.append(handrail)

    # Lower stone rail
    low_rail = s3d.at(s3d.material(s3d.box("stone_low_rail", 60, 1720, 50), *STONE), x=280, y=0, z=320)
    parts.append(low_rail)

    # Two mossy stone flower boxes with pine trim and pink blossoms
    for idx, fy in enumerate((-480, 480)):
        box = s3d.at(s3d.material(s3d.box(f"flower_box_{idx}", 180, 420, 220), *STONE), x=220, y=fy, z=60)
        trim = s3d.at(s3d.material(s3d.box(f"flower_trim_{idx}", 190, 430, 30), *PINE), x=220, y=fy, z=280)
        soil = s3d.at(s3d.material(s3d.box(f"flower_soil_{idx}", 150, 380, 40), *BARK), x=220, y=fy, z=310)
        parts.extend([box, trim, soil])
        for b_idx, by in enumerate((fy - 110, fy, fy + 110)):
            bloom = s3d.at(s3d.material(s3d.box(f"blossom_{idx}_{b_idx}", 90, 90, 90), *BLOSSOM), x=220, y=by, z=350)
            parts.append(bloom)

    return s3d.assembly("shenmue_sakura_balcony_planter", *parts)
