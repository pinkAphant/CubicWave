"""Aged pine and mossy stone second-story balcony railing with flower boxes."""
import sand3d as s3d

PINE = ("pine", "#7C5836")
STONE = ("rock", "#5C6B57")
MOSS = ("moss", "#4E6B3E")
BLOSSOM = ("bark", "#E898B0")

WIDTH = 1800
DEPTH = 650


def build():
    parts = []
    # Bracketed wooden deck at z=0..60
    deck = s3d.at(s3d.material(s3d.box("balcony_deck", WIDTH, DEPTH, 60), *PINE), z=0)
    parts.append(deck)

    # Three stone balustrade posts at z=60..960
    for idx, px in enumerate((-820, 0, 820)):
        post = s3d.at(s3d.material(s3d.box(f"stone_post_{idx}", 110, 110, 900), *STONE), x=px, y=240, z=60)
        parts.append(post)

    # Mossy stone flower troughs on outer posts
    for idx, px in enumerate((-820, 820)):
        trough = s3d.at(s3d.material(s3d.box(f"flower_trough_{idx}", 160, 180, 160), *STONE), x=px, y=180, z=380)
        moss = s3d.at(s3d.material(s3d.box(f"trough_moss_{idx}", 140, 160, 40), *MOSS), x=px, y=180, z=540)
        parts.extend([trough, moss])
        for f_idx, fx in enumerate((-40, 0, 40)):
            fl = s3d.at(s3d.material(s3d.box(f"blossom_{idx}_{f_idx}", 36, 36, 50), *BLOSSOM), x=px + fx, y=180, z=580)
            parts.append(fl)

    # Pine handrail and lower rail at z=960..1050
    with s3d.facets(8):
        top_rail = s3d.at(s3d.material(s3d.cylinder("pine_handrail", 64, WIDTH), *PINE), x=-WIDTH // 2, y=240, z=990, ry=90)
        bot_rail = s3d.at(s3d.material(s3d.cylinder("pine_lower_rail", 48, WIDTH), *PINE), x=-WIDTH // 2, y=240, z=240, ry=90)
        parts.extend([top_rail, bot_rail])

    return s3d.assembly("shenmue_sakura_balcony_planter", *parts)
