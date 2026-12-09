"""Illuminated wooden bookshelf 'book nook' miniature alleyway insert."""
import sand3d as s3d

WALNUT = ("walnut", "#4E301B")
BRICK = ("ceramic", "#9C4A3B")
COBBLE = ("rock", "#686A6E")
LAMP = ("light", "#FFE169")
BOOK_COLORS = ["#B83B5E", "#6A2E4A", "#F08A5D", "#E9B872", "#2A9D8F", "#264653"]


def build():
    parts = []
    # Outer walnut bookshelf box (110 x 185 x 240)
    parts.append(s3d.at(s3d.material(s3d.box("shelf_back", 110, 12, 240), *WALNUT), y=86, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_left", 12, 185, 240), *WALNUT), x=-49, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_right", 12, 185, 240), *WALNUT), x=49, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_top", 86, 185, 14), *WALNUT), z=226))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_mid", 86, 185, 12), *WALNUT), z=115))
    parts.append(s3d.at(s3d.material(s3d.box("shelf_bot", 86, 185, 12), *WALNUT), z=0))

    # Miniature brick facades on side walls
    parts.append(s3d.at(s3d.material(s3d.box("brick_facade_l", 8, 140, 180), *BRICK), x=-39, y=10, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("brick_facade_r", 8, 140, 180), *BRICK), x=39, y=10, z=127))

    # Cobblestone lane floor
    parts.append(s3d.at(s3d.material(s3d.box("cobble_lane", 66, 160, 10), *COBBLE), y=0, z=12))

    # Glowing streetlamp post
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("lamp_post", 8, 140), *WALNUT), x=22, y=40, z=22))
        parts.append(s3d.at(s3d.material(s3d.sphere("lamp_glow", 24), *LAMP), x=22, y=40, z=156))

    # Miniature book spines
    for i, col in enumerate(BOOK_COLORS):
        bx = -24 + (i % 3) * 16
        bz = 127 if i < 3 else 12
        parts.append(s3d.at(s3d.material(s3d.box(f"book_{i}", 12, 42, 68), "plastic", col), x=bx, y=20, z=bz))

    return s3d.assembly("cozy_book_nook_diorama_alley", *parts)
