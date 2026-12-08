"""Dune-buggy sand paddle tire with twelve raised scoop paddles."""
import sand3d as s3d

WIDTH = 320
DIAMETER = 760
RIM_D = 440
RIM_W = 220
PADDLE_H = 48
PADDLE_W = 110

RUBBER = ("rubber", "#1e2024")
ORANGE = ("painted_metal", "#d85824")


def build():
    with s3d.facets(14):
        carcass = s3d.at(
            s3d.material(s3d.tube("sand_tire_carcass", DIAMETER, RIM_D, WIDTH), *RUBBER),
            z=DIAMETER // 2,
            rx=90,
        )
        rim = s3d.at(
            s3d.material(s3d.cylinder("spun_steel_rim", RIM_D, RIM_W), *ORANGE),
            z=DIAMETER // 2,
            rx=90,
        )

    parts = [carcass, rim]
    for i in range(12):
        deg = i * 30
        rad = (DIAMETER - PADDLE_H) // 2
        paddle = s3d.at(
            s3d.material(s3d.box(f"scoop_paddle_{i}", PADDLE_W, WIDTH, PADDLE_H), *RUBBER),
            y=rad,
            z=DIAMETER // 2,
            rz=deg,
        )
        parts.append(paddle)

    return s3d.assembly("wheel_sand_paddle_dune", *parts)
