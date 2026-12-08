"""Folding cookout beer-garden table and two benches with red solo cups."""
import sand3d as s3d

PINE = ("pine", "#D4A662")
STEEL = ("steel", "#2E6A38")
CUP_RED = ("plastic", "#D82228")
PLATE = ("ceramic", "#F2EFE8")

TABLE_W = 2000
TABLE_D = 750
TABLE_H = 780
BENCH_W = 1800
BENCH_D = 300
BENCH_H = 450


def build():
    parts = []
    # Table top planks (z=720..780)
    for i in range(5):
        py = -290 + i * 145
        plank = s3d.at(
            s3d.material(s3d.box(f"table_plank_{i}", TABLE_W, 135, 60), *PINE),
            y=py,
            z=TABLE_H - 60,
        )
        parts.append(plank)

    # Folding green angle-iron legs (z=0..720)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 44, 44, TABLE_H - 60), *STEEL),
                x=sx * (TABLE_W // 2 - 120),
                y=sy * (TABLE_D // 2 - 80),
                z=0,
            )
            parts.append(leg)

    # Two benches (z=0..450)
    for side, by in [("front", -TABLE_D // 2 - BENCH_D // 2 - 20), ("back", TABLE_D // 2 + BENCH_D // 2 + 20)]:
        bench_seat = s3d.at(
            s3d.material(s3d.box(f"bench_seat_{side}", BENCH_W, BENCH_D, 44), *PINE),
            y=by,
            z=BENCH_H - 44,
        )
        parts.append(bench_seat)
        for sx in (-1, 1):
            bleg = s3d.at(
                s3d.material(s3d.box(f"bench_leg_{side}_{sx}", 40, 40, BENCH_H - 44), *STEEL),
                x=sx * (BENCH_W // 2 - 120),
                y=by,
                z=0,
            )
            parts.append(bleg)

    # Red solo cups and plates on table
    with s3d.facets(8):
        for i, (cx, cy) in enumerate([(-600, -150), (0, 120), (600, -120), (-300, 180), (400, 160)]):
            cup = s3d.at(
                s3d.material(s3d.cone(f"solo_cup_{i}", 72, 110, d2=92), *CUP_RED),
                x=cx,
                y=cy,
                z=TABLE_H,
            )
            parts.append(cup)
        for i, (px, py) in enumerate([(-400, 0), (300, -100), (700, 100)]):
            plate = s3d.at(
                s3d.material(s3d.cylinder(f"paper_plate_{i}", 220, 16), *PLATE),
                x=px,
                y=py,
                z=TABLE_H,
            )
            parts.append(plate)

    return s3d.assembly("sd_picnic_table_beer_garden_folding_set", *parts)
