"""Three-wheeled auto-rickshaw tuk-tuk with open rear bench and canopy."""
import sand3d as s3d

GREEN = ("painted_metal", "#248858")
YELLOW = ("fabric", "#e4b428")
RUBBER = ("rubber", "#1e2024")
STEEL = ("steel", "#2d3238")
GLASS = ("glass", "#d8ecef")

WHEEL_D = 480
WHEEL_W = 120


def build():
    parts = []
    # Three rubber tires (front 1, rear 2)
    with s3d.facets(14):
        front_tire = s3d.at(
            s3d.material(s3d.cylinder("front_tire", WHEEL_D, WHEEL_W), *RUBBER),
            x=-WHEEL_W // 2,
            y=-1020,
            z=WHEEL_D // 2,
            ry=90,
        )
        rear_tire_l = s3d.at(
            s3d.material(s3d.cylinder("rear_tire_l", WHEEL_D, WHEEL_W), *RUBBER),
            x=-520,
            y=780,
            z=WHEEL_D // 2,
            ry=90,
        )
        rear_tire_r = s3d.at(
            s3d.material(s3d.cylinder("rear_tire_r", WHEEL_D, WHEEL_W), *RUBBER),
            x=520 - WHEEL_W,
            y=780,
            z=WHEEL_D // 2,
            ry=90,
        )
        parts.extend([front_tire, rear_tire_l, rear_tire_r])

    # Front fork & steering column
    front_fork = s3d.at(
        s3d.material(s3d.box("front_fork", 44, 44, 460), *STEEL),
        y=-1020,
        z=240,
    )
    steer_col = s3d.at(
        s3d.material(s3d.box("steering_column", 60, 60, 680), *STEEL),
        y=-760,
        z=240,
    )
    handlebar = s3d.at(
        s3d.material(s3d.box("handlebar", 480, 36, 36), *STEEL),
        y=-760,
        z=920,
    )
    parts.extend([front_fork, steer_col, handlebar])

    # Front green fairing cowl & floorboard
    floorboard = s3d.at(
        s3d.material(s3d.box("floorboard", 760, 1680, 44), *GREEN),
        y=40,
        z=220,
    )
    front_cowl = s3d.at(
        s3d.material(s3d.box("front_cowl", 620, 560, 420), *GREEN),
        y=-780,
        z=264,
    )
    parts.extend([floorboard, front_cowl])

    # Open-sided rear passenger bench
    bench_seat = s3d.at(
        s3d.material(s3d.box("rear_bench_seat", 920, 420, 80), *RUBBER),
        y=420,
        z=480,
    )
    bench_back = s3d.at(
        s3d.material(s3d.box("rear_bench_back", 920, 80, 480), *RUBBER),
        y=640,
        z=560,
    )
    parts.extend([bench_seat, bench_back])

    # Windshield
    windshield = s3d.at(
        s3d.material(s3d.box("windshield", 560, 16, 420), *GLASS),
        y=-540,
        z=684,
        rx=-10,
    )
    parts.append(windshield)

    # Yellow fabric canopy roof on 4 corner posts
    canopy_roof = s3d.at(
        s3d.material(s3d.box("canopy_roof", 1040, 1760, 64), *YELLOW),
        y=60,
        z=1676,
    )
    parts.append(canopy_roof)
    for px in (-460, 460):
        for py in (-540, 740):
            post = s3d.at(
                s3d.material(s3d.box(f"canopy_post_{px}_{py}", 36, 36, 1412), *STEEL),
                x=px,
                y=py,
                z=264,
            )
            parts.append(post)

    return s3d.assembly("roadtrip_micro_tuk_tuk_cab", *parts)
