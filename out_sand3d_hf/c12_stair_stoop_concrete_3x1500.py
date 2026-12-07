"""c12_stair_stoop_concrete_3x1500: 3000x1500x750 suburban cast concrete front entry stoop.

1800 mm wide centered flight of 5 chamfered concrete steps (150 rise) rising to a
1800x600 upper entry landing at z=750, flanked by low concrete curbs carrying black
square-tube railings with vertical balusters.
"""
import sand3d as s3d

CONCRETE = ("concrete", "#9e9d97")
BLACK = ("painted_metal", "#262a2e")

RISE, GOING, N = 150, 180, 5
FLIGHT_W = 1800


def build():
    parts = []

    # Low concrete side curbs flanking the flight (full tile width envelope).
    for i, cx in enumerate((-1200, 1200)):
        parts.append(s3d.material(
            s3d.chamfer(s3d.at(s3d.box(f"side_curb_{i}", 600, 1500, 100), x=cx, z=0), 10, "top"),
            *CONCRETE))

    # 5 chamfered concrete steps (individual blocks stepping up toward +Y).
    for k in range(N):
        y0 = -750 + GOING * k
        parts.append(s3d.material(
            s3d.chamfer(s3d.at(s3d.box(f"step_{k}", FLIGHT_W, GOING, RISE * (k + 1)),
                                y=y0 + GOING / 2, z=0), 10, "top"), *CONCRETE))

    # Upper entry stoop landing at z=750 (y 150..750).
    parts.append(s3d.material(
        s3d.chamfer(s3d.at(s3d.box("entry_landing", FLIGHT_W, 600, 750), y=450, z=0), 10, "top"),
        *CONCRETE))

    # Black square-tube railings on the curbs.
    for i, cx in enumerate((-1200, 1200)):
        for j, py in enumerate((-700, -400, -100)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"rail_post_{i}_{j}", 40, 40, 550), x=cx, y=py, z=100), *BLACK))
        parts.append(s3d.material(
            s3d.at(s3d.box(f"rail_top_{i}", 40, 880, 40), x=cx, y=-300, z=650), *BLACK))
        for j, py in enumerate((-550, -250, 50)):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"rail_baluster_{i}_{j}", 25, 25, 550), x=cx, y=py, z=100), *BLACK))

    return s3d.assembly("c12_stair_stoop_concrete_3x1500", *parts)
