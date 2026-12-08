"""Angled birch-plywood floor rack holding five complete skateboards."""
import sand3d as s3d

BIRCH = ("birch", "#D9BA8C")
OAK = ("oak", "#C6935A")
ALU = ("aluminium", "#D0D6DC")
RUBBER_RED = ("rubber", "#FF595E")
RUBBER_BLUE = ("rubber", "#42B8FF")
STEEL = ("steel", "#343A40")

WIDTH = 420
DEPTH = 380
HEIGHT = 960


def build():
    parts = []
    # Angled birch-plywood A-frame rack (420 x 380 x 960)
    base_plate = s3d.at(
        s3d.material(s3d.box("rack_base_plate", WIDTH, DEPTH, 24), *BIRCH),
        z=0,
    )
    back_post_l = s3d.at(
        s3d.material(s3d.box("rack_back_post_l", 28, 28, HEIGHT - 24), *BIRCH),
        x=-WIDTH // 2 + 14,
        y=DEPTH // 2 - 14,
        z=24,
    )
    back_post_r = s3d.at(
        s3d.material(s3d.box("rack_back_post_r", 28, 28, HEIGHT - 24), *BIRCH),
        x=WIDTH // 2 - 14,
        y=DEPTH // 2 - 14,
        z=24,
    )
    top_rail = s3d.at(
        s3d.material(s3d.box("rack_top_rail", WIDTH, 28, 28), *BIRCH),
        y=DEPTH // 2 - 14,
        z=HEIGHT - 28,
    )
    mid_rail = s3d.at(
        s3d.material(s3d.box("rack_mid_rail", WIDTH, 24, 24), *BIRCH),
        y=DEPTH // 2 - 24,
        z=480,
    )
    parts.extend([base_plate, back_post_l, back_post_r, top_rail, mid_rail])

    # 5 complete skateboards resting upright in slots against the rack
    with s3d.facets(8):
        for i in range(5):
            sx = -160 + i * 80
            sy = 100 - i * 12
            sz = 24 + (i % 2) * 16
            deck = s3d.at(
                s3d.material(s3d.box(f"skate_deck_{i}", 180, 22, 760), *OAK),
                x=sx,
                y=sy,
                z=sz,
            )
            parts.append(deck)
            for wx in (-55, 55):
                for wy in (-32, 32):
                    wheel = s3d.at(
                        s3d.material(
                            s3d.cylinder(f"skate_wheel_{i}_{wx}_{wy}", 24, 18),
                            *(RUBBER_RED if i % 2 == 0 else RUBBER_BLUE),
                        ),
                        x=sx + wx,
                        y=sy + wy,
                        z=sz + 120,
                        rx=90,
                    )
                    parts.append(wheel)

    return s3d.assembly("hobby_skateboard_rack_5deck", *parts)
