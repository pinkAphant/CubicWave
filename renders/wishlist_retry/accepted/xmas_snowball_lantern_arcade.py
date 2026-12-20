"""Miniature London phone-booth snow lantern with a snowman and glowing roof bulb."""
import sand3d as s3d

RED = ("painted_metal", "#C92A2A")
GLASS = ("glass", "#E6F4F8")
SNOW = ("snow", "#FAF7F2")
GLOW = ("light", "#FFE45E")
ORANGE = ("painted_metal", "#E67E22")

WIDTH = 145
DEPTH = 145
HEIGHT = 290


def build():
    parts = []
    # Open-bottom phone booth frame seated at z=0
    base = s3d.at(s3d.material(s3d.box("booth_base_frame", WIDTH, DEPTH, 14), *RED), z=0)
    parts.append(base)

    for i, (x, y) in enumerate(((-64, -64), (64, -64), (-64, 64), (64, 64))):
        post = s3d.at(s3d.material(s3d.box(f"booth_corner_post_{i}", 17, 17, 256), *RED), x=x, y=y, z=14)
        parts.append(post)

    # Glass panes on 3 sides (open front -Y)
    pane_back = s3d.at(s3d.material(s3d.box("booth_glass_back", 112, 10, 240), *GLASS), y=64, z=14)
    pane_left = s3d.at(s3d.material(s3d.box("booth_glass_left", 10, 112, 240), *GLASS), x=-64, z=14)
    pane_right = s3d.at(s3d.material(s3d.box("booth_glass_right", 10, 112, 240), *GLASS), x=64, z=14)
    parts.extend([pane_back, pane_left, pane_right])

    # Red crown roof + glowing roof bulb reaching z=290
    roof = s3d.at(s3d.material(s3d.box("booth_crown_roof", WIDTH, DEPTH, 20), *RED), z=270)
    with s3d.facets(8):
        bulb = s3d.at(s3d.material(s3d.sphere("roof_glow_bulb", 24), *GLOW), z=250)
    parts.extend([roof, bulb])

    # Snowman inside the booth seated on base at z=14
    with s3d.facets(8):
        snow_base = s3d.at(s3d.material(s3d.sphere("snowman_lower_body", 68), *SNOW), z=14)
        snow_head = s3d.at(s3d.material(s3d.sphere("snowman_head", 46), *SNOW), z=72)
        snow_nose = s3d.at(s3d.material(s3d.cone("snowman_carrot_nose", 16, 22), *ORANGE), y=-22, z=92, rx=90)
    parts.extend([snow_base, snow_head, snow_nose])

    return s3d.assembly("xmas_snowball_lantern_arcade", *parts)
