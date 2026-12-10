"""Shenmue PS2-style tea_garden balcony planter seated at z=0: bamboo (#b5a167) and dark bronze (#4a3d2e) second-story wooden balcony railing with flower boxes and bracketed deck. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BAMBOO = ("oak", "#b5a167")
BRONZE = ("steel", "#4a3d2e")
PINE = ("pine", "#8a6a42")
LEAF = ("leaf", "#3f7a3a")
BLOSSOM = ("painted_metal", "#d88a9a")


def build():
    parts = []
    # Bracketed wooden deck floor at z=0..120
    parts.append(s3d.at(s3d.material(s3d.box("deck_floor", 1800, 650, 120), *PINE), y=0, z=0))
    # Front & side railing posts + top rail at z=120..1050
    for px in (-840, -420, 0, 420, 840):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_{px}", 60, 60, 930), *BAMBOO), x=px, y=-295, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("front_rail", 1800, 64, 64), *BAMBOO), y=-295, z=986))
    parts.append(s3d.at(s3d.material(s3d.box("front_mid_rail", 1800, 44, 44), *BAMBOO), y=-295, z=520))
    for sx in (-870, 870):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 60, 600, 60), *BAMBOO), x=sx, y=0, z=986))
        parts.append(s3d.at(s3d.material(s3d.box(f"side_post_{sx}", 60, 60, 930), *BAMBOO), x=sx, y=270, z=120))
    # Two flower boxes with leafy shrubs and pink blossoms
    for bx in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"flower_box_{bx}", 420, 180, 220), *BRONZE), x=bx, y=-295, z=420))
        with s3d.facets(8):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"shrub_{bx}", 200), *LEAF), x=bx, y=-295, z=620))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"blossom_{bx}", 90), *BLOSSOM), x=bx, y=-295, z=760))
    return s3d.assembly("shenmue_tea_balcony_planter", *parts)
