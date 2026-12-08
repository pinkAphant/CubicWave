"""Compact cedar A-frame outdoor picnic table with attached benches and umbrella hole."""
import sand3d as s3d

OAK = ("oak", "#B58352")
BENCH_OAK = ("oak", "#A67648")
STEEL = ("brushed_steel", "#9AA0A6")

TOP_Z = 500
TOP_T = 40


def build():
    parts = []
    # 5 slatted tabletop planks (920 x 540 x 40 at z=500..540)
    for i in range(5):
        py = -216 + i * 108
        plank = s3d.at(
            s3d.material(s3d.box(f"top_plank_{i}", 920, 96, TOP_T), *OAK),
            y=py,
            z=TOP_Z,
        )
        parts.append(plank)

    # Twin attached benches (920 x 220 x 40 at z=260..300)
    for side, by in [("front", -330), ("back", 330)]:
        bench = s3d.at(
            s3d.material(s3d.box(f"bench_{side}", 920, 220, 40), *BENCH_OAK),
            y=by,
            z=260,
        )
        parts.append(bench)

    # Bolted A-frame legs (4 legs at x=+-380, y=+-220, z=0..500)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, TOP_Z), *STEEL),
                x=sx * 380,
                y=sy * 220,
                z=0,
            )
            parts.append(leg)

    # Cross tie beams connecting legs under tabletop
    for sx in (-1, 1):
        tie = s3d.at(
            s3d.material(s3d.box(f"tie_{sx}", 40, 440, 40), *STEEL),
            x=sx * 380,
            z=220,
        )
        parts.append(tie)

    return s3d.assembly("cozy_picnic_table_kids_cedar", *parts)
