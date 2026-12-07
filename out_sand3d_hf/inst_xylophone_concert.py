"""Tabletop trapezoidal birch concert xylophone with 12 walnut tone bars and two mallets."""
import sand3d as s3d

BIRCH = ("birch", "#D6B27E")
WALNUT = ("walnut", "#6A3E24")
FELT = ("fabric", "#222428")
RUBBER = ("rubber", "#2B2D32")

WIDTH = 620
DEPTH_BASS = 320
DEPTH_TREBLE = 180
BOX_H = 72
BASE_T = 12
WALL_T = 14
FELT_H = 10
BAR_H = 16
BAR_W = 36
N_BARS = 12


def build():
    parts = []
    hx = WIDTH // 2
    yb = DEPTH_BASS // 2
    yt = DEPTH_TREBLE // 2

    # Trapezoidal bottom resonator plate
    base_prof = s3d.poly([(-hx, -yb), (hx, -yt), (hx, yt), (-hx, yb)])
    base = s3d.at(s3d.material(s3d.extrude("resonator_base", base_prof, BASE_T), *BIRCH), z=0)
    parts.append(base)

    # Left and right end walls
    wall_h = BOX_H - BASE_T
    left_wall = s3d.at(
        s3d.material(s3d.box("left_end_wall", WALL_T, DEPTH_BASS, wall_h), *BIRCH),
        x=-hx + WALL_T // 2,
        z=BASE_T,
    )
    right_wall = s3d.at(
        s3d.material(s3d.box("right_end_wall", WALL_T, DEPTH_TREBLE, wall_h), *BIRCH),
        x=hx - WALL_T // 2,
        z=BASE_T,
    )
    parts.extend([left_wall, right_wall])

    # Front and back angled side rails
    ix = hx - WALL_T
    # Interpolate inner Y at +-ix
    y_at_ix_b = int(round(yb - (yb - yt) * (WALL_T / WIDTH)))
    y_at_ix_t = int(round(yt + (yb - yt) * (WALL_T / WIDTH)))
    front_prof = s3d.poly([
        (-ix, -y_at_ix_b),
        (ix, -y_at_ix_t),
        (ix, -y_at_ix_t + WALL_T),
        (-ix, -y_at_ix_b + WALL_T),
    ])
    back_prof = s3d.poly([
        (-ix, y_at_ix_b - WALL_T),
        (ix, y_at_ix_t - WALL_T),
        (ix, y_at_ix_t),
        (-ix, y_at_ix_b),
    ])
    front_rail = s3d.at(
        s3d.material(s3d.extrude("front_resonator_rail", front_prof, wall_h), *BIRCH),
        z=BASE_T,
    )
    back_rail = s3d.at(
        s3d.material(s3d.extrude("back_resonator_rail", back_prof, wall_h), *BIRCH),
        z=BASE_T,
    )
    parts.extend([front_rail, back_rail])

    # Black felt support strips seated atop the side rails
    felt_front = s3d.at(
        s3d.material(s3d.extrude("front_felt_strip", front_prof, FELT_H), *FELT),
        z=BOX_H,
    )
    felt_back = s3d.at(
        s3d.material(s3d.extrude("back_felt_strip", back_prof, FELT_H), *FELT),
        z=BOX_H,
    )
    parts.extend([felt_front, felt_back])

    # 12 graduated walnut tone bars
    bar_z = BOX_H + FELT_H
    x_start = -275
    x_end = 275
    for i in range(N_BARS):
        t = i / (N_BARS - 1)
        bx = int(round(x_start + (x_end - x_start) * t))
        blen = int(round(310 - (310 - 170) * t))
        bar = s3d.at(
            s3d.material(s3d.box(f"tone_bar_{i + 1:02d}", BAR_W, blen, BAR_H), *WALNUT),
            x=bx,
            z=bar_z,
        )
        parts.append(bar)

    # Two birch-handled rubber-ball mallets resting across the bars
    mallet_z = bar_z + BAR_H
    with s3d.facets(8):
        for idx, (mx, head_y) in enumerate([(-70, -115), (70, 115)], start=1):
            shaft = s3d.at(
                s3d.material(s3d.cylinder(f"mallet_shaft_{idx}", 10, 220), *BIRCH),
                x=mx,
                y=110,
                z=mallet_z,
                rx=90,
            )
            head = s3d.at(
                s3d.material(s3d.sphere(f"mallet_head_{idx}", 22), *RUBBER),
                x=mx,
                y=head_y,
                z=mallet_z,
            )
            parts.extend([shaft, head])

    return s3d.assembly("inst_xylophone_concert", *parts)
