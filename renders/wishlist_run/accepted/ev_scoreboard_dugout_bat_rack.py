"""Portable steel sideline bat rack holding 8 birch bats and 6 blue batting helmets."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
BIRCH = ("birch", "#CFA468")
HELMET = ("plastic", "#204888")

WIDTH = 1650
DEPTH = 580
HEIGHT = 1180


def build():
    parts = []
    # Steel base frame seated at z=0
    for sx in (-785, 785):
        for sy in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{sx}_{sy}", 60, 60, 1120), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", WIDTH, DEPTH, 60), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_mid_shelf", WIDTH, DEPTH, 40), *STEEL), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("rack_top_bar", WIDTH, 60, 60), *STEEL), z=1120))

    # 8 birch baseball bats standing upright in front cradle
    with s3d.facets(8):
        for i in range(8):
            bx = -630 + i * 180
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"birch_bat_{i}", 34, 960), *BIRCH), x=bx, y=-120, z=40))
            parts.append(s3d.at(s3d.material(s3d.cone(f"birch_barrel_{i}", 34, 120, d2=56), *BIRCH), x=bx, y=-120, z=1000))

    # 6 slotted blue batting helmets on mid shelf
    with s3d.facets(8):
        for i in range(6):
            hx = -600 + i * 240
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"batting_helmet_{i}", 210, 110), *HELMET), x=hx, y=60, z=560))

    return s3d.assembly("ev_scoreboard_dugout_bat_rack", *parts)
