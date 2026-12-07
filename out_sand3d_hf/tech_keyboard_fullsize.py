"""Vintage heavy beige full-size 104-key mechanical keyboard."""
import sand3d as s3d

BEIGE = ("plastic", "#DDD6C3")
CREAM = ("plastic", "#ECE6D8")
TAUPE = ("plastic", "#B5AEA0")
GREEN = ("light", "#39DC6A")


def build():
    s_bot = s3d.at(s3d.rect(456, 168), z=0)
    s_mid = s3d.at(s3d.rect(456, 168), z=16)
    s_top = s3d.at(s3d.rect(456, 148), y=10, z=28)
    deck = s3d.material(s3d.loft("keyboard_wedge_deck", s_bot, s_mid, s_top), *BEIGE)

    parts = [deck]

    # Function row (F1-F12)
    for idx, (fx, fw) in enumerate([(-196, 20), (-132, 74), (-46, 74), (40, 74)]):
        f_block = s3d.at(
            s3d.material(s3d.box(f"fn_key_block_{idx}", fw, 16, 14), *TAUPE),
            x=fx,
            y=54,
            z=28,
        )
        parts.append(f_block)

    # Alpha keycap block (4 stepped rows)
    for row in range(4):
        alpha_row = s3d.at(
            s3d.material(s3d.box(f"alpha_row_{row}", 254, 16, 14), *CREAM),
            x=-78,
            y=-46 + row * 22,
            z=24 + row,
        )
        parts.append(alpha_row)

    # Spacebar row
    spacebar = s3d.at(
        s3d.material(s3d.box("spacebar_key", 118, 16, 14), *CREAM),
        x=-84,
        y=-66,
        z=22,
    )
    mod_left = s3d.at(
        s3d.material(s3d.box("mod_keys_left", 48, 16, 14), *TAUPE),
        x=-182,
        y=-66,
        z=22,
    )
    mod_right = s3d.at(
        s3d.material(s3d.box("mod_keys_right", 56, 16, 14), *TAUPE),
        x=18,
        y=-66,
        z=22,
    )
    parts.extend([spacebar, mod_left, mod_right])

    # Navigation + arrow cluster
    nav_cluster = s3d.at(
        s3d.material(s3d.box("nav_cluster_keys", 54, 34, 14), *TAUPE),
        x=92,
        y=10,
        z=26,
    )
    arrow_cluster = s3d.at(
        s3d.material(s3d.box("arrow_cluster_keys", 54, 32, 14), *TAUPE),
        x=92,
        y=-56,
        z=22,
    )
    numpad = s3d.at(
        s3d.material(s3d.box("numpad_keys", 76, 86, 14), *CREAM),
        x=176,
        y=-22,
        z=25,
    )
    parts.extend([nav_cluster, arrow_cluster, numpad])

    # 3 green lock indicator pips
    for i in range(3):
        pip = s3d.at(
            s3d.material(s3d.box(f"lock_led_{i}", 10, 10, 10), *GREEN),
            x=154 + i * 20,
            y=54,
            z=24,
        )
        parts.append(pip)

    return s3d.assembly("tech_keyboard_fullsize", *parts)
