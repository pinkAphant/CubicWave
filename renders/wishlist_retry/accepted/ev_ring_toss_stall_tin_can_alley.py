"""Stylized low-poly 2200x1300x2350 mm tin can alley ring toss stall."""
import sand3d as s3d

PINE = ("pine", "#B8884E")
ALUM = ("aluminium", "#C2C8CE")
GREEN = ("painted_metal", "#2E7D4F")
RED = ("painted_metal", "#C9342C")

WIDTH = 2200
DEPTH = 1300
HEIGHT = 2350


def build():
    parts = []
    # Triple-shelf pine gallery frame (back at +Y, front counter at -Y)
    for sx in (-1020, 1020):
        for sy in (-570, 570):
            post = s3d.at(
                s3d.material(s3d.box(f"gallery_post_{sx}_{sy}", 70, 70, HEIGHT - 60), *PINE),
                x=sx,
                y=sy,
                z=0,
            )
            parts.append(post)

    # Front counter (z=880..960) & back triple shelves (z=920, 1320, 1720)
    counter = s3d.at(
        s3d.material(s3d.box("front_counter", WIDTH, 420, 80), *PINE),
        x=0,
        y=-440,
        z=880,
    )
    parts.append(counter)

    for sz in (920, 1320, 1720):
        shelf = s3d.at(
            s3d.material(s3d.box(f"back_shelf_{sz}", WIDTH - 140, 320, 40), *PINE),
            x=0,
            y=480,
            z=sz,
        )
        parts.append(shelf)

    # Top canopy roof (z=2290..2350)
    roof = s3d.at(
        s3d.material(s3d.box("top_canopy", WIDTH, DEPTH, 60), *GREEN),
        x=0,
        y=0,
        z=HEIGHT - 60,
    )
    parts.append(roof)

    # Stacked ribbed aluminium tin cans on shelves
    with s3d.facets(8):
        for row, sz in enumerate((960, 1360, 1760)):
            for cx in (-720, -360, 0, 360, 720):
                can = s3d.at(
                    s3d.material(s3d.cylinder(f"tin_can_{row}_{cx}", 110, 180), *ALUM),
                    x=cx,
                    y=480,
                    z=sz,
                )
                parts.append(can)

        # Front counter softball basket & target cans
        basket = s3d.at(
            s3d.material(s3d.box("softball_basket", 480, 280, 160), *RED),
            x=-620,
            y=-440,
            z=960,
        )
        parts.append(basket)
        for cx in (120, 340, 560):
            tgt = s3d.at(
                s3d.material(s3d.cylinder(f"target_can_{cx}", 100, 160), *ALUM),
                x=cx,
                y=-440,
                z=960,
            )
            parts.append(tgt)

    return s3d.assembly("ev_ring_toss_stall_tin_can_alley", *parts)
