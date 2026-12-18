"""Postwar concrete and rust-red steel cute raised engawa patio with lantern."""
import sand3d as s3d

CONCRETE = ("concrete", "#9A9B97")
RUST = ("painted_metal", "#8F3D2E")
PINE = ("pine", "#B88A52")
LANTERN_LIGHT = ("light", "#FFD27A")

WIDTH = 2200
DEPTH = 1200
HEIGHT = 450


def build():
    parts = []
    # Raw concrete base slab seated at z=0
    slab = s3d.at(s3d.material(s3d.box("engawa_concrete_slab", WIDTH, DEPTH, 120), *CONCRETE), z=0)
    parts.append(slab)

    # Stepping stone on left front
    with s3d.facets(8):
        stone = s3d.at(s3d.material(s3d.cylinder("stepping_stone", 360, 60), *CONCRETE), x=-820, y=-420, z=120)
        parts.append(stone)

    # Raised wooden engawa deck on right
    deck_frame = s3d.at(s3d.material(s3d.box("engawa_rust_frame", 1280, 820, 140), *RUST), x=380, y=120, z=120)
    deck_planks = s3d.at(s3d.material(s3d.box("engawa_pine_planks", 1240, 780, 40), *PINE), x=380, y=120, z=260)
    parts.extend([deck_frame, deck_planks])

    # Low rust-red steel rail on back edge
    for rx in (-180, 380, 940):
        post = s3d.at(s3d.material(s3d.box(f"rail_post_{rx}", 40, 40, 220), *RUST), x=rx, y=520, z=300)
        parts.append(post)
    rail_top = s3d.at(s3d.material(s3d.box("rail_top_bar", 1160, 44, 40), *RUST), x=380, y=520, z=520)
    parts.append(rail_top)

    # Ceramic lantern on left rear
    lantern_base = s3d.at(s3d.material(s3d.box("lantern_base", 220, 220, 120), *CONCRETE), x=-820, y=340, z=120)
    lantern_glow = s3d.at(s3d.material(s3d.box("lantern_glow", 140, 140, 160), *LANTERN_LIGHT), x=-820, y=340, z=240)
    lantern_roof = s3d.at(s3d.material(s3d.box("lantern_roof", 260, 260, 80), *RUST), x=-820, y=340, z=400)
    parts.extend([lantern_base, lantern_glow, lantern_roof])

    return s3d.assembly("shenmue_conc_cute_engawa_patio", *parts)
