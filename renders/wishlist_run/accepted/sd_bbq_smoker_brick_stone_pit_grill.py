"""Masonry brick backyard BBQ pit with limestone ledges and glowing charcoal bed."""
import sand3d as s3d

BRICK = ("concrete", "#9E4834")
ROCK = ("rock", "#7A7D80")
STEEL = ("steel", "#282C32")
EMBER = ("light", "#FF521E")

W, D, H = 1380, 820, 1080


def build():
    parts = []
    # Red-brick U-shaped hearth (1280 x 720 x 860)
    hearth_base = s3d.at(s3d.material(s3d.box("brick_hearth_base", 1280, 720, 120), *BRICK), z=0)
    hearth_back = s3d.at(s3d.material(s3d.box("brick_hearth_back", 1280, 140, 740), *BRICK), y=290, z=120)
    hearth_l = s3d.at(s3d.material(s3d.box("brick_hearth_left", 140, 580, 740), *BRICK), x=-570, y=-70, z=120)
    hearth_r = s3d.at(s3d.material(s3d.box("brick_hearth_right", 140, 580, 740), *BRICK), x=570, y=-70, z=120)
    parts.extend([hearth_base, hearth_back, hearth_l, hearth_r])

    # Glowing charcoal bed inside hearth
    with s3d.facets(8):
        coal_bed = s3d.at(s3d.material(s3d.cylinder("glowing_charcoal_bed", 420, 60), *EMBER), y=40, z=120)
        parts.append(coal_bed)

    # Limestone side ledges (1380 x 820 x 60 at z=860)
    ledge_front = s3d.at(s3d.material(s3d.box("limestone_ledge_front", W, 220, 60), *ROCK), y=-300, z=860)
    ledge_l = s3d.at(s3d.material(s3d.box("limestone_ledge_left", 180, 600, 60), *ROCK), x=-600, y=110, z=860)
    ledge_r = s3d.at(s3d.material(s3d.box("limestone_ledge_right", 180, 600, 60), *ROCK), x=600, y=110, z=860)
    parts.extend([ledge_front, ledge_l, ledge_r])

    # Iron cooking grate (z=920..940)
    grate_frame = s3d.at(s3d.material(s3d.box("iron_grate_frame", 980, 520, 20), *STEEL), y=20, z=920)
    parts.append(grate_frame)
    for i in range(6):
        bar = s3d.at(s3d.material(s3d.box(f"grate_bar_{i}", 16, 520, 20), *STEEL), x=-400 + i * 160, y=20, z=920)
        parts.append(bar)

    return s3d.assembly("sd_bbq_smoker_brick_stone_pit_grill", *parts)
