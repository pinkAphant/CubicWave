"""Thick 3-ring office binder standing upright with navy spine, label, and paper block."""
import sand3d as s3d

NAVY = ("plastic", "#264A7A")
WHITE = ("plastic", "#F2EFE6")
CHROME = ("chrome", "#D8DDE3")
PAPER = ("plastic", "#EDE8DC")

WIDTH = 64
DEPTH = 268
HEIGHT = 314
COVER_T = 10


def build():
    parts = []
    # Twin 10 mm hard cover boards
    left_cover = s3d.at(
        s3d.material(s3d.box("binder_cover_left", COVER_T, DEPTH, HEIGHT), *NAVY),
        x=-(WIDTH // 2 - COVER_T // 2),
        z=0,
    )
    right_cover = s3d.at(
        s3d.material(s3d.box("binder_cover_right", COVER_T, DEPTH, HEIGHT), *NAVY),
        x=WIDTH // 2 - COVER_T // 2,
        z=0,
    )
    # Spine connecting the covers at -Y
    spine = s3d.at(
        s3d.material(s3d.box("binder_spine_navy", WIDTH - 2 * COVER_T, 14, HEIGHT), *NAVY),
        y=-(DEPTH // 2 - 11),
        z=0,
    )
    # Recessed cream paper block (>= 36 mm thick)
    paper = s3d.at(
        s3d.material(s3d.box("binder_paper_block", WIDTH - 2 * COVER_T, DEPTH - 28, HEIGHT - 20), *PAPER),
        y=4,
        z=10,
    )
    # White spine label bar on -Y face
    label = s3d.at(
        s3d.material(s3d.box("binder_spine_label", 28, 10, 92), *WHITE),
        y=-(DEPTH // 2 - 5),
        z=164,
    )
    parts.extend([left_cover, right_cover, spine, paper, label])

    # Chrome finger-pull ring grommet
    with s3d.facets(8):
        ring = s3d.at(
            s3d.material(s3d.cylinder("binder_finger_ring", 24, 10), *CHROME),
            y=-(DEPTH // 2 - 10),
            z=54,
            rx=90,
        )
        parts.append(ring)

    return s3d.assembly("desk_binder_ring_upright", *parts)
