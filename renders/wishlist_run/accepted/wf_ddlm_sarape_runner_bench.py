"""Wooden fiesta bench draped with a multi-banded woven serape runner."""
import sand3d as s3d

PINE = ("pine", "#A67646")
SARAPE_RED = ("fabric", "#D92525")
SARAPE_GOLD = ("fabric", "#E8B820")
SARAPE_TEAL = ("fabric", "#1E8A8A")
SARAPE_WHITE = ("fabric", "#F2EFE6")

BENCH_W = 1350
BENCH_D = 420
BENCH_H = 480


def build():
    parts = []
    # Four chunky pine legs (100 x 100 x 380)
    for sx in (-1, 1):
        for sy in (-1, 1):
            leg = s3d.at(
                s3d.material(s3d.box(f"bench_leg_{sx}_{sy}", 100, 100, 380), *PINE),
                x=sx * 580,
                y=sy * 150,
                z=0,
            )
            parts.append(leg)

    # Pine bench seat (1350 x 420 x 60 at z=380..440)
    seat = s3d.at(
        s3d.material(s3d.box("bench_seat", BENCH_W, BENCH_D, 60), *PINE),
        x=0,
        y=0,
        z=380,
    )
    parts.append(seat)

    # Multi-banded woven serape runner draped over seat (z=440..480)
    runner_main = s3d.at(
        s3d.material(s3d.box("serape_runner_main", 1150, 380, 24), *SARAPE_RED),
        x=0,
        y=0,
        z=440,
    )
    runner_band_1 = s3d.at(
        s3d.material(s3d.box("serape_band_gold", 1150, 60, 16), *SARAPE_GOLD),
        x=0,
        y=-110,
        z=464,
    )
    runner_band_2 = s3d.at(
        s3d.material(s3d.box("serape_band_teal", 1150, 60, 16), *SARAPE_TEAL),
        x=0,
        y=110,
        z=464,
    )
    runner_band_3 = s3d.at(
        s3d.material(s3d.box("serape_band_white", 1150, 40, 16), *SARAPE_WHITE),
        x=0,
        y=0,
        z=464,
    )
    parts.extend([runner_main, runner_band_1, runner_band_2, runner_band_3])

    return s3d.assembly("wf_ddlm_sarape_runner_bench", *parts)
