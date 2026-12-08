"""Mirrored parabolic solar dish cooker with wheeled U-frame stand and tripod boom."""
import math
import sand3d as s3d

STEEL = ("steel", "#484C52")
CHROME = ("chrome", "#CFD6DC")
KETTLE = ("steel", "#26282C")
RUBBER = ("rubber", "#1E2024")

WIDTH = 1350
DEPTH = 1350
HEIGHT = 1480


def build():
    parts = []

    # Wheeled steel U-frame stand seated at z=0
    for side, sx in [("left", -1), ("right", 1)]:
        with s3d.facets(12):
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"stand_wheel_{side}", 140, 48), *RUBBER),
                x=sx * 580,
                y=0,
                z=70,
                ry=90,
            )
            parts.append(wheel)

        leg = s3d.at(
            s3d.material(s3d.box(f"stand_leg_{side}", 44, 44, 720), *STEEL),
            x=sx * 540,
            y=0,
            z=70,
        )
        parts.append(leg)

    crossbar = s3d.at(
        s3d.material(s3d.box("stand_crossbar", 1124, 44, 44), *STEEL),
        x=0,
        y=0,
        z=320,
    )
    parts.append(crossbar)

    # 1250 mm diameter faceted chrome dish reflector (z=790..1480)
    with s3d.facets(20):
        dish_outer = s3d.at(
            s3d.material(s3d.cylinder("parabolic_reflector", 1250, 120), *CHROME),
            x=0,
            y=0,
            z=790,
        )
        dish_cut = s3d.at(
            s3d.cone("parabolic_cavity_cut", 1120, 110, d2=220),
            x=0,
            y=0,
            z=800,
        )
        dish = s3d.cut(dish_outer, dish_cut)
        parts.append(dish)

    # Central tripod boom supporting black kettle ring at z=1480
    for idx, (bx, by) in enumerate([(-260, -150), (260, -150), (0, 280)]):
        boom = s3d.at(
            s3d.material(s3d.box(f"tripod_boom_{idx}", 24, 24, 560), *STEEL),
            x=bx,
            y=by,
            z=820,
            rx=-by * 0.04,
            ry=bx * 0.04,
        )
        parts.append(boom)

    with s3d.facets(12):
        kettle_ring = s3d.at(
            s3d.material(s3d.torus("kettle_support_ring", 220, 24), *KETTLE),
            x=0,
            y=0,
            z=HEIGHT - 24,
        )
        parts.append(kettle_ring)

    return s3d.assembly("wind_solar_parabolic_cooker", *parts)
