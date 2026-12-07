"""Vertical stepped brass gallery art frame with abstract geometric botanical relief."""
import sand3d as s3d

BRASS = ("brass", "#CE9E44")
MAT_CREAM = ("plastic", "#F4F0E5")
EMERALD = ("plastic", "#2E694D")
MUSTARD = ("plastic", "#E4B140")
CHARCOAL = ("plastic", "#272B32")

WIDTH = 460
DEPTH = 36
HEIGHT = 640
FACE = 34


def build():
    parts = []
    inner_w = WIDTH - 2 * FACE
    inner_h = HEIGHT - 2 * FACE

    left_stile = s3d.at(
        s3d.material(s3d.box("frame_stile_left", FACE, DEPTH, HEIGHT), *BRASS),
        x=-(WIDTH // 2 - FACE // 2),
        z=0,
    )
    right_stile = s3d.at(
        s3d.material(s3d.box("frame_stile_right", FACE, DEPTH, HEIGHT), *BRASS),
        x=WIDTH // 2 - FACE // 2,
        z=0,
    )
    bottom_rail = s3d.at(
        s3d.material(s3d.box("frame_rail_bottom", inner_w, DEPTH, FACE), *BRASS),
        z=0,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("frame_rail_top", inner_w, DEPTH, FACE), *BRASS),
        z=HEIGHT - FACE,
    )
    parts.extend([left_stile, right_stile, bottom_rail, top_rail])

    # Recessed cream mat board (>= 14 mm thick)
    mat_board = s3d.at(
        s3d.material(s3d.box("cream_mat_board", inner_w, 16, inner_h), *MAT_CREAM),
        y=6,
        z=FACE,
    )
    parts.append(mat_board)

    # Abstract geometric botanical relief slabs
    pot = s3d.at(
        s3d.material(s3d.box("botanical_pot_charcoal", 136, 10, 140), *CHARCOAL),
        y=-7,
        z=100,
    )
    stem = s3d.at(
        s3d.material(s3d.box("botanical_stem_emerald", 26, 10, 220), *EMERALD),
        y=-7,
        z=240,
    )
    leaf_left = s3d.at(
        s3d.material(s3d.box("botanical_leaf_left", 110, 10, 64), *EMERALD),
        x=-56,
        y=-12,
        z=300,
        ry=-24,
    )
    leaf_right = s3d.at(
        s3d.material(s3d.box("botanical_leaf_right", 110, 10, 64), *EMERALD),
        x=56,
        y=-12,
        z=350,
        ry=24,
    )
    with s3d.facets(12):
        bloom = s3d.at(
            s3d.material(s3d.cylinder("botanical_bloom_mustard", 112, 10), *MUSTARD),
            y=-12,
            z=440,
            rx=90,
        )
    parts.extend([pot, stem, leaf_left, leaf_right, bloom])

    return s3d.assembly("decor_frame_art_portrait", *parts)
