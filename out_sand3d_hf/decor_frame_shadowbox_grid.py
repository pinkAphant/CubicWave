"""Unified 3-pane gallery triptych wall shadowbox frame with geometric bay sculptures."""
import sand3d as s3d

BIRCH = ("birch", "#D5B17E")
CREAM = ("plastic", "#F4EFE4")
TEAL = ("ceramic", "#2E8B8B")
OCHRE = ("ceramic", "#D9A438")
CORAL = ("ceramic", "#E06D53")

WIDTH = 900
DEPTH = 48
HEIGHT = 340
STILE_W = 30
RAIL_H = 40
BAY_W = 260
BAY_H = 260


def build():
    parts = []
    # Outer horizontal rails (full width 900 mm)
    bottom_rail = s3d.at(
        s3d.material(s3d.box("shadowbox_rail_bottom", WIDTH, DEPTH, RAIL_H), *BIRCH),
        z=0,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("shadowbox_rail_top", WIDTH, DEPTH, RAIL_H), *BIRCH),
        z=HEIGHT - RAIL_H,
    )
    parts.extend([bottom_rail, top_rail])

    # Two outer stiles + two internal vertical mullions (all 260 mm tall between rails)
    stile_xs = [-435, -145, 145, 435]
    for idx, sx in enumerate(stile_xs):
        name = f"shadowbox_stile_{idx + 1}"
        stile = s3d.at(
            s3d.material(s3d.box(name, STILE_W, DEPTH, BAY_H), *BIRCH),
            x=sx,
            z=RAIL_H,
        )
        parts.append(stile)

    # 3 separate cream backing panels inside each 260 x 260 mm bay (no mullion overlap)
    for idx, bx in enumerate([-290, 0, 290], start=1):
        backing = s3d.at(
            s3d.material(s3d.box(f"shadowbox_cream_backing_{idx}", BAY_W, 14, BAY_H), *CREAM),
            x=bx,
            y=13,
            z=RAIL_H,
        )
        parts.append(backing)

    # Bay 1 (left, x=-290): Teal sphere/dome relief protruding forward (-Y)
    with s3d.facets(12):
        teal_relief = s3d.at(
            s3d.material(s3d.dome("bay1_teal_sphere_relief", 136, 26), *TEAL),
            x=-290,
            y=6,
            z=170,
            rx=90,
        )
        parts.append(teal_relief)

    # Bay 2 (center, x=0): Ochre arch
    arch_left = s3d.at(
        s3d.material(s3d.box("bay2_ochre_pier_left", 34, 24, 96), *OCHRE),
        x=-44,
        y=-6,
        z=100,
    )
    arch_right = s3d.at(
        s3d.material(s3d.box("bay2_ochre_pier_right", 34, 24, 96), *OCHRE),
        x=44,
        y=-6,
        z=100,
    )
    arch_lintel = s3d.at(
        s3d.material(s3d.box("bay2_ochre_arch_top", 122, 24, 42), *OCHRE),
        x=0,
        y=-6,
        z=196,
    )
    parts.extend([arch_left, arch_right, arch_lintel])

    # Bay 3 (right, x=+290): Coral prism
    coral_prism = s3d.at(
        s3d.material(s3d.wedge("bay3_coral_prism", 130, 24, 140), *CORAL),
        x=290,
        y=-6,
        z=100,
    )
    parts.append(coral_prism)

    return s3d.assembly("decor_frame_shadowbox_grid", *parts)
