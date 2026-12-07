"""Shelf-filling row of 4 thick office ring binders in navy, crimson, forest, charcoal."""
import sand3d as s3d

SPINE_MATS = [
    ("navy", ("plastic", "#264A7A")),
    ("crimson", ("plastic", "#B8342E")),
    ("forest", ("plastic", "#2E6B4B")),
    ("charcoal", ("plastic", "#34383F")),
]
WHITE = ("plastic", "#F2EFE6")
CHROME = ("chrome", "#D8DDE3")
PAPER = ("plastic", "#EDE8DC")

BINDER_W = 64
DEPTH = 268
HEIGHT = 314
COVER_T = 10


def build():
    parts = []
    for idx, (label_name, mat) in enumerate(SPINE_MATS):
        cx = -96 + idx * BINDER_W
        left_cover = s3d.at(
            s3d.material(s3d.box(f"binder_{label_name}_cover_l", COVER_T, DEPTH, HEIGHT), *mat),
            x=cx - (BINDER_W // 2 - COVER_T // 2),
            z=0,
        )
        right_cover = s3d.at(
            s3d.material(s3d.box(f"binder_{label_name}_cover_r", COVER_T, DEPTH, HEIGHT), *mat),
            x=cx + (BINDER_W // 2 - COVER_T // 2),
            z=0,
        )
        spine = s3d.at(
            s3d.material(s3d.box(f"binder_{label_name}_spine", BINDER_W - 2 * COVER_T, 14, HEIGHT), *mat),
            x=cx,
            y=-(DEPTH // 2 - 11),
            z=0,
        )
        paper = s3d.at(
            s3d.material(s3d.box(f"binder_{label_name}_paper", BINDER_W - 2 * COVER_T, DEPTH - 28, HEIGHT - 20), *PAPER),
            x=cx,
            y=4,
            z=10,
        )
        label = s3d.at(
            s3d.material(s3d.box(f"binder_{label_name}_label", 28, 10, 88), *WHITE),
            x=cx,
            y=-(DEPTH // 2 - 5),
            z=164,
        )
        parts.extend([left_cover, right_cover, spine, paper, label])

        with s3d.facets(6):
            ring = s3d.at(
                s3d.material(s3d.cylinder(f"binder_{label_name}_ring", 22, 10), *CHROME),
                x=cx,
                y=-(DEPTH // 2 - 10),
                z=54,
                rx=90,
            )
            parts.append(ring)

    return s3d.assembly("desk_binder_row_4", *parts)
