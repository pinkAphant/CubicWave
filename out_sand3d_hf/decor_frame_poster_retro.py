"""Large framed retro concert wall poster with Bauhaus graphic relief bars."""
import sand3d as s3d

BLACK_METAL = ("painted_metal", "#23262B")
NAVY = ("plastic", "#1F3354")
CRIMSON = ("plastic", "#D83E35")
CYAN = ("plastic", "#3BB5D8")
CREAM = ("plastic", "#F2ECE0")

WIDTH = 620
DEPTH = 28
HEIGHT = 920
FACE = 22


def build():
    parts = []
    inner_w = WIDTH - 2 * FACE
    inner_h = HEIGHT - 2 * FACE

    left_stile = s3d.at(
        s3d.material(s3d.box("frame_stile_left", FACE, DEPTH, HEIGHT), *BLACK_METAL),
        x=-(WIDTH // 2 - FACE // 2),
        z=0,
    )
    right_stile = s3d.at(
        s3d.material(s3d.box("frame_stile_right", FACE, DEPTH, HEIGHT), *BLACK_METAL),
        x=WIDTH // 2 - FACE // 2,
        z=0,
    )
    bottom_rail = s3d.at(
        s3d.material(s3d.box("frame_rail_bottom", inner_w, DEPTH, FACE), *BLACK_METAL),
        z=0,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("frame_rail_top", inner_w, DEPTH, FACE), *BLACK_METAL),
        z=HEIGHT - FACE,
    )
    parts.extend([left_stile, right_stile, bottom_rail, top_rail])

    # Thick 16 mm dark navy poster panel
    poster_panel = s3d.at(
        s3d.material(s3d.box("navy_poster_panel", inner_w, 16, inner_h), *NAVY),
        y=6,
        z=FACE,
    )
    parts.append(poster_panel)

    # Bold Bauhaus graphic bars (>= 10 mm thick)
    bar_crimson = s3d.at(
        s3d.material(s3d.box("bauhaus_bar_crimson", 420, 10, 68), *CRIMSON),
        x=-20,
        y=-3,
        z=480,
        ry=32,
    )
    bar_cyan = s3d.at(
        s3d.material(s3d.box("bauhaus_bar_cyan", 380, 10, 48), *CYAN),
        x=20,
        y=-7,
        z=260,
        ry=32,
    )
    bar_cream_v = s3d.at(
        s3d.material(s3d.box("bauhaus_bar_cream_vert", 44, 10, 280), *CREAM),
        x=-140,
        y=-7,
        z=540,
    )
    with s3d.facets(12):
        disc_cream = s3d.at(
            s3d.material(s3d.cylinder("bauhaus_disc_cream", 150, 10), *CREAM),
            x=90,
            y=-2,
            z=640,
            rx=90,
        )
    parts.extend([bar_crimson, bar_cyan, bar_cream_v, disc_cream])

    return s3d.assembly("decor_frame_poster_retro", *parts)
