"""Grand Apothecary Potion Cabinet 1180x460x2050 mm seated at z=0."""
import sand3d as s3d

WALNUT = ("walnut", "#523420")
BRASS = ("brass", "#D8A84E")
GLASS = ("glass", "#D8F2F8")
FLASK_COLORS = [
    ("potion_red", "#D42626"),
    ("potion_blue", "#2658D4"),
    ("potion_green", "#26A848"),
    ("potion_purple", "#8E38B8"),
    ("potion_amber", "#E08820"),
]


def build():
    parts = []
    # Lower walnut cabinet (z=0..920)
    bot_plinth = s3d.at(s3d.material(s3d.box("cabinet_plinth", 1180, 460, 80), *WALNUT), z=0)
    bot_box = s3d.at(s3d.material(s3d.box("cabinet_lower", 1140, 420, 840), *WALNUT), z=80)
    parts.extend([bot_plinth, bot_box])

    # 4 brass drawer pulls on front (-Y)
    for i, dz in enumerate((220, 420, 620, 800)):
        pull = s3d.at(s3d.material(s3d.box(f"drawer_pull_{i}", 120, 24, 24), *BRASS), y=-218, z=dz)
        parts.append(pull)

    # Upper open display shelves (z=920..2050)
    for i, (sx, sy) in enumerate(((-560, -180), (560, -180), (-560, 180), (560, 180))):
        post = s3d.at(s3d.material(s3d.box(f"upper_post_{i}", 60, 60, 1130), *WALNUT), x=sx, y=sy, z=920)
        parts.append(post)

    for i, sz in enumerate((1180, 1480, 1780)):
        shelf = s3d.at(s3d.material(s3d.box(f"display_shelf_{i}", 1180, 460, 36), *WALNUT), z=sz)
        parts.append(shelf)

    top_crown = s3d.at(s3d.material(s3d.box("cabinet_crown", 1180, 460, 50), *WALNUT), z=2000)
    parts.append(top_crown)

    # 30 colorful flasks across 3 shelves (10 per shelf)
    with s3d.facets(8):
        for s_idx, sz in enumerate((1216, 1516, 1816)):
            for f_idx in range(10):
                fx = -450 + f_idx * 100
                fname, hcol = FLASK_COLORS[(s_idx * 3 + f_idx) % len(FLASK_COLORS)]
                flask = s3d.at(s3d.material(s3d.cylinder(f"flask_{s_idx}_{f_idx}", 56, 140), "glass", hcol), x=fx, y=-40, z=sz)
                parts.append(flask)

    return s3d.assembly("alchemy_rack_grand_cabinet", *parts)
