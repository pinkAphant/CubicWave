"""Tabletop coffin curio shelf with three stepped display ledges."""
import sand3d as s3d

PINE = ("pine", "#2C2428")
BRASS = ("brass", "#C99838")

WIDTH = 320
DEPTH = 160
HEIGHT = 540


def build():
    parts = []
    # Stepped coffin silhouette frame: 12 mm side rails, 12 mm top/bottom rails
    for side, sx in [("left", -1), ("right", 1)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"coffin_side_{side}", 12, DEPTH, HEIGHT), *PINE), x=sx * (WIDTH // 2 - 6), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("coffin_bottom_rail", WIDTH - 24, DEPTH, 12), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("coffin_top_rail", WIDTH - 24, DEPTH, 12), *PINE), z=HEIGHT - 12))

    # Three zig-zagging display ledges (z = 120, 260, 400)
    for i, lz in enumerate([120, 260, 400]):
        parts.append(s3d.at(s3d.material(s3d.box(f"display_ledge_{i}", WIDTH - 24, DEPTH - 20, 12), *PINE), z=lz))

    # Brass corner brackets at the 4 outer corners
    for sx in (-1, 1):
        for sz in (0, HEIGHT - 12):
            parts.append(s3d.at(s3d.material(s3d.box(f"brass_bracket_{sx}_{sz}", 16, 16, 12), *BRASS), x=sx * (WIDTH // 2 - 8), y=-DEPTH // 2 + 8, z=sz))

    return s3d.assembly("sd_coffin_shelf_mini_desk_curio", *parts)
