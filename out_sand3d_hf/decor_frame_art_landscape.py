"""Chunky gallery-framed horizontal landscape art piece with modernist relief blocks."""
import sand3d as s3d

WALNUT = ("walnut", "#664125")
MAT_CREAM = ("plastic", "#F2EDE2")
SKY_COBALT = ("plastic", "#3C74A8")
HILL_TERRA = ("plastic", "#D16C4B")
SUN_AMBER = ("light", "#F2B642")

WIDTH = 720
DEPTH = 36
HEIGHT = 520
FACE = 38


def build():
    parts = []
    # Mitered/stepped perimeter frame: left & right full height, top & bottom between stiles
    inner_w = WIDTH - 2 * FACE
    inner_h = HEIGHT - 2 * FACE

    left_stile = s3d.at(
        s3d.material(s3d.box("frame_stile_left", FACE, DEPTH, HEIGHT), *WALNUT),
        x=-(WIDTH // 2 - FACE // 2),
        z=0,
    )
    right_stile = s3d.at(
        s3d.material(s3d.box("frame_stile_right", FACE, DEPTH, HEIGHT), *WALNUT),
        x=WIDTH // 2 - FACE // 2,
        z=0,
    )
    bottom_rail = s3d.at(
        s3d.material(s3d.box("frame_rail_bottom", inner_w, DEPTH, FACE), *WALNUT),
        z=0,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("frame_rail_top", inner_w, DEPTH, FACE), *WALNUT),
        z=HEIGHT - FACE,
    )
    parts.extend([left_stile, right_stile, bottom_rail, top_rail])

    # Recessed cream backing mat (>= 12 mm thick)
    mat_panel = s3d.at(
        s3d.material(s3d.box("cream_backing_mat", inner_w, 14, inner_h), *MAT_CREAM),
        y=6,
        z=FACE,
    )
    parts.append(mat_panel)

    # Stepped modernist horizon relief blocks
    sky_block = s3d.at(
        s3d.material(s3d.box("cobalt_sky_relief", 580, 10, 210), *SKY_COBALT),
        y=-6,
        z=236,
    )
    hill_back = s3d.at(
        s3d.material(s3d.box("terracotta_hill_back", 580, 10, 130), *HILL_TERRA),
        y=-6,
        z=70,
    )
    hill_front = s3d.at(
        s3d.material(s3d.wedge("terracotta_hill_front", 360, 10, 96), *HILL_TERRA),
        x=-90,
        y=-12,
        z=70,
    )
    with s3d.facets(12):
        sun_disc = s3d.at(
            s3d.material(s3d.cylinder("amber_sun_disc", 92, 10), *SUN_AMBER),
            x=150,
            y=-7,
            z=300,
            rx=90,
        )
    parts.extend([sky_block, hill_back, hill_front, sun_disc])

    return s3d.assembly("decor_frame_art_landscape", *parts)
