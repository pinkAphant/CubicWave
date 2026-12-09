"""ev_dunk_tank_elevated_scaffold — 1900x1800x2850 mm elevated-scaffold dunk tank.

High-rise `steel` (#4a5058) scaffold frame holding an elevated dunk seat above a deep
rectangular `painted_metal` (#226898) catch pool.
"""
import sand3d as s3d

STEEL = ("steel", "#4A5058")
POOL = ("painted_metal", "#226898")
WATER = ("water", "#3FA9F5")
SEAT = ("painted_metal", "#C83232")

W, D, H = 1900, 1800, 2850


def build():
    parts = []
    # deep rectangular catch pool (open box)
    pool = s3d.box("catch_pool", W, D, 1000)
    pool = s3d.cut(pool, s3d.at(s3d.box("pool_cavity", W - 120, D - 120, 900), z=100))
    parts.append(s3d.material(pool, *POOL))
    parts.append(s3d.material(s3d.at(s3d.box("pool_water", W - 140, D - 140, 620), z=100), *WATER))

    # high-rise scaffold frame: 4 corner posts + top beams
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"scaffold_post_{sx}_{sy}", 90, 90, H - 1000),
                       x=sx * (W / 2 - 45), y=sy * (D / 2 - 45), z=1000), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("top_beam_front", W, 90, 90), y=-(D / 2 - 45), z=H - 90), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("top_beam_back", W, 90, 90), y=(D / 2 - 45), z=H - 90), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("top_beam_left", 90, D - 180, 90), x=-(W / 2 - 45), z=H - 90), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("top_beam_right", 90, D - 180, 90), x=(W / 2 - 45), z=H - 90), *STEEL))

    # elevated dunk seat platform + seat
    parts.append(s3d.material(s3d.at(s3d.box("seat_platform", 700, 700, 60), z=1700), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("seat_post", 120, 120, 640), z=1760), *STEEL))
    parts.append(s3d.material(s3d.at(s3d.box("seat_bench", 500, 420, 80), z=2400), *SEAT))
    return s3d.assembly("ev_dunk_tank_elevated_scaffold", *parts)
