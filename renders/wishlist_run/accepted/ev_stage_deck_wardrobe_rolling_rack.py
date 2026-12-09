"""Backstage steel Z-base garment rack hung with 8 faceted stage costumes."""
import sand3d as s3d

STEEL = ("steel", "#C4CCD4")
FABRIC = ("fabric", "#A82848")
CHROME = ("chrome", "#D8DEE6")

WIDTH = 1550
DEPTH = 620
HEIGHT = 1850


def build():
    parts = []
    # Z-base steel garment rack frame (z=0..1850)
    for sx in (-1, 1):
        foot = s3d.at(s3d.material(s3d.box(f"z_foot_{sx}", 60, DEPTH, 40), *STEEL), x=sx * (WIDTH // 2 - 30), z=0)
        post = s3d.at(s3d.material(s3d.box(f"z_post_{sx}", 44, 44, HEIGHT - 40), *STEEL), x=sx * (WIDTH // 2 - 30), z=40)
        parts.extend([foot, post])

    top_bar = s3d.at(s3d.material(s3d.box("top_hanger_bar", WIDTH - 60, 36, 36), *CHROME), z=HEIGHT - 36)
    parts.append(top_bar)

    # 8 faceted stage costumes on hangers
    with s3d.facets(6):
        for i in range(8):
            cx = -612 + i * 175
            hanger_stem = s3d.at(s3d.material(s3d.cylinder(f"hanger_stem_{i}", 12, 120), *CHROME), x=cx, z=HEIGHT - 156)
            garment = s3d.at(s3d.material(s3d.cone(f"costume_{i}", 180, 960, d2=110), *FABRIC), x=cx, z=HEIGHT - 1116)
            parts.extend([hanger_stem, garment])

    return s3d.assembly("ev_stage_deck_wardrobe_rolling_rack", *parts)
