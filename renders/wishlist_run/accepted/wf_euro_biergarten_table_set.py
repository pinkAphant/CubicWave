"""Folding pine biergarten table and twin benches on dark green iron legs."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
IRON = ("painted_metal", "#264D36")

TABLE_W = 2200
TABLE_D = 720
TABLE_H = 780
BENCH_W = 2200
BENCH_D = 320
BENCH_H = 460


def build():
    parts = []
    # Table top planks (z = 720..780)
    for i in range(5):
        py = -280 + i * 140
        plank = s3d.at(
            s3d.material(s3d.box(f"table_plank_{i}", TABLE_W, 130, 60), *PINE),
            y=py,
            z=TABLE_H - 60,
        )
        parts.append(plank)

    # Table folding iron legs (z = 0..720)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 44, 44, TABLE_H - 60), *IRON),
                x=sx * (TABLE_W // 2 - 120),
                y=sy * (TABLE_D // 2 - 80),
                z=0,
            )
            parts.append(leg)

    # Twin benches (z = 0..460)
    for side, by in (("front", -565), ("back", 565)):
        seat = s3d.at(
            s3d.material(s3d.box(f"bench_seat_{side}", BENCH_W, BENCH_D, 44), *PINE),
            y=by,
            z=BENCH_H - 44,
        )
        parts.append(seat)
        for sx in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"bench_leg_{side}_{sx}", 40, 40, BENCH_H - 44), *IRON),
                x=sx * (BENCH_W // 2 - 140),
                y=by,
                z=0,
            )
            parts.append(leg)

    return s3d.assembly("wf_euro_biergarten_table_set", *parts)
