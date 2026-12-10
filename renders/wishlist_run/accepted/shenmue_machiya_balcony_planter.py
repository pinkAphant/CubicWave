"""Shenmue PS2-style machiya_charcoal balcony planter seated at z=0: charred yakisugi cedar (#262528) and warm shoji paper (#f2ead8) second-story wooden balcony railing with flower boxes and bracketed deck. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

YAKISUGI = ("walnut", "#262528")
SHOJI = ("light", "#f2ead8")
PINE = ("pine", "#8a6a48")
LEAF = ("leaf", "#3a7a3c")
BLOSSOM = ("painted_metal", "#d85a7a")


def build():
    parts = []
    # Bracketed wooden deck at z=0..120
    deck = s3d.at(s3d.box("balcony_deck", 650, 1050, 120), x=0, y=0, z=0)
    parts.append(s3d.material(deck, *YAKISUGI))

    # Front and side railing posts + top rail at z=120..960
    for sx in (-290, 290):
        for sy in (-490, 0, 490):
            post = s3d.at(s3d.box(f"rail_post_{sx}_{sy}", 44, 44, 840), x=sx, y=sy, z=120)
            parts.append(s3d.material(post, *YAKISUGI))

    front_rail = s3d.at(s3d.box("front_top_rail", 620, 56, 48), x=0, y=-490, z=912)
    side_rail_l = s3d.at(s3d.box("side_top_rail_l", 56, 1010, 48), x=-290, y=0, z=912)
    side_rail_r = s3d.at(s3d.box("side_top_rail_r", 56, 1010, 48), x=290, y=0, z=912)
    parts.extend([s3d.material(front_rail, *YAKISUGI), s3d.material(side_rail_l, *YAKISUGI), s3d.material(side_rail_r, *YAKISUGI)])

    # Shoji paper privacy panels on side rails
    for sx in (-290, 290):
        panel = s3d.at(s3d.box(f"shoji_panel_{sx}", 20, 940, 520), x=sx, y=0, z=240)
        parts.append(s3d.material(panel, *SHOJI))

    # Front flower box with leafy shrubs and pink blossoms
    fbox = s3d.at(s3d.box("front_flower_box", 520, 140, 180), x=0, y=-440, z=120)
    parts.append(s3d.material(fbox, *PINE))
    with s3d.facets(8):
        for i, bx in enumerate((-160, 0, 160)):
            shrub = s3d.at(s3d.sphere(f"shrub_{i}", 130), x=bx, y=-440, z=280)
            parts.append(s3d.material(shrub, *LEAF))
            bloom = s3d.at(s3d.sphere(f"blossom_{i}", 64), x=bx, y=-440, z=380)
            parts.append(s3d.material(bloom, *BLOSSOM))

    return s3d.assembly("shenmue_machiya_balcony_planter", *parts)
