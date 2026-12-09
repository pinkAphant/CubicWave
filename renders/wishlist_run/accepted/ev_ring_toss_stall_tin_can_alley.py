"""Stylized low-poly ring toss stall (tin can alley) with triple-shelf gallery and front counter."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
ALUM = ("aluminium", "#C2C8CE")
RED = ("painted_metal", "#C9342C")
BLUE = ("painted_metal", "#2E68A8")
YELLOW = ("painted_metal", "#E8B838")

WIDTH = 2200
DEPTH = 1300
HEIGHT = 2350


def build():
    parts = []
    # Triple-shelf pine gallery frame (z=0..2350)
    for sx in (-1040, 1040):
        for sy in (-590, 590):
            post = s3d.at(
                s3d.material(s3d.box(f"gallery_post_{sx}_{sy}", 80, 80, HEIGHT), *PINE),
                x=sx,
                y=sy,
                z=0,
            )
            parts.append(post)

    # Front counter (z=860..940)
    counter = s3d.at(
        s3d.material(s3d.box("front_counter", WIDTH, 420, 80), *PINE),
        y=-440,
        z=860,
    )
    parts.append(counter)

    # Back & side gallery shelves (z=1280, 1680, 2080)
    for sz in (1280, 1680, 2080):
        shelf = s3d.at(
            s3d.material(s3d.box(f"gallery_shelf_{sz}", WIDTH - 160, 320, 40), *PINE),
            y=430,
            z=sz,
        )
        parts.append(shelf)

    # Stacked ribbed aluminium tin cans on shelves
    with s3d.facets(12):
        for i, cx in enumerate((-720, -360, 0, 360, 720)):
            can = s3d.at(
                s3d.material(s3d.cylinder(f"tin_can_{i}", 110, 180), *ALUM),
                x=cx,
                y=430,
                z=1320,
            )
            parts.append(can)

        # Front counter softball basket & target cans
        basket = s3d.at(
            s3d.material(s3d.cylinder("ring_basket", 320, 160), *BLUE),
            x=-680,
            y=-440,
            z=940,
        )
        parts.append(basket)

        for i, cx in enumerate((120, 340, 560, 780)):
            tgt = s3d.at(
                s3d.material(s3d.cylinder(f"target_can_{i}", 90, 160), *(RED if i % 2 == 0 else YELLOW)),
                x=cx,
                y=-440,
                z=940,
            )
            parts.append(tgt)

    return s3d.assembly("ev_ring_toss_stall_tin_can_alley", *parts)
