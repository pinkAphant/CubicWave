"""Long-scale 4-string electric bass guitar in tubular black steel floor stand."""
import sand3d as s3d

STEEL = ("steel", "#24272B")
BLUE = ("glossy_plastic", "#264A7A")
CREAM = ("plastic", "#F2EFE6")
BLACK = ("plastic", "#1B1D21")
CHROME = ("chrome", "#D6DBE1")
BIRCH = ("birch", "#DEC08E")
RUBBER = ("rubber", "#23262A")


def _bass_body_profile():
    pts = [
        (0, -210),
        (135, -195),
        (170, -100),
        (125, 10),
        (145, 115),
        (110, 175),
        (45, 130),
        (25, 155),
        (-25, 155),
        (-65, 225),
        (-115, 200),
        (-115, 70),
        (-130, -10),
        (-170, -100),
        (-135, -195),
    ]
    return s3d.poly(pts)


def build():
    parts = []

    # Tubular black steel floor stand at z=0 (420 x 360 mm)
    with s3d.facets(6):
        for side, sx in (("left", -1), ("right", 1)):
            base_leg = s3d.at(
                s3d.material(s3d.box(f"stand_base_leg_{side}", 22, 334, 20), *STEEL),
                x=sx * 197,
                y=0,
                z=4,
            )
            foot_front = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_front_{side}", 26, 16), *RUBBER),
                x=sx * 197,
                y=-167,
                z=0,
            )
            foot_rear = s3d.at(
                s3d.material(s3d.cylinder(f"stand_foot_rear_{side}", 26, 16), *RUBBER),
                x=sx * 197,
                y=167,
                z=0,
            )
            parts.extend([base_leg, foot_front, foot_rear])

        rear_cross = s3d.at(
            s3d.material(s3d.box("stand_rear_crossbar", 400, 22, 22), *STEEL),
            x=0,
            y=130,
            z=12,
        )
        rear_upright = s3d.at(
            s3d.material(s3d.cylinder("stand_upright_post", 24, 620), *STEEL),
            x=0,
            y=130,
            z=20,
        )
        neck_yoke = s3d.at(
            s3d.material(s3d.box("stand_neck_yoke", 92, 140, 22), *RUBBER),
            x=0,
            y=65,
            z=630,
        )
        cradle = s3d.at(
            s3d.material(s3d.box("stand_lower_cradle", 220, 140, 20), *RUBBER),
            x=0,
            y=65,
            z=110,
        )
        parts.extend([rear_cross, rear_upright, neck_yoke, cradle])

    # Bass guitar upright (rx=90: local +Y -> +Z, local +Z -> -Y)
    body = s3d.at(
        s3d.material(s3d.extrude("bass_body", _bass_body_profile(), 44), *BLUE),
        x=0,
        y=22,
        z=335,
        rx=90,
    )
    pickguard = s3d.at(
        s3d.material(s3d.box("cream_pickguard", 150, 12, 220), *CREAM),
        x=32,
        y=-24,
        z=220,
    )
    bridge = s3d.at(
        s3d.material(s3d.box("chrome_bridge", 86, 16, 46), *CHROME),
        x=0,
        y=-34,
        z=190,
    )
    pickup_a = s3d.at(
        s3d.material(s3d.box("split_pickup_a", 48, 16, 28), *BLACK),
        x=-24,
        y=-30,
        z=325,
    )
    pickup_b = s3d.at(
        s3d.material(s3d.box("split_pickup_b", 48, 16, 28), *BLACK),
        x=26,
        y=-30,
        z=305,
    )
    neck = s3d.at(
        s3d.material(s3d.box("birch_neck", 44, 22, 540), *BIRCH),
        x=0,
        y=-4,
        z=500,
    )
    headstock = s3d.at(
        s3d.material(s3d.box("bass_headstock", 78, 18, 160), *BIRCH),
        x=-10,
        y=-10,
        z=1030,
    )
    parts.extend([body, pickguard, bridge, pickup_a, pickup_b, neck, headstock])

    with s3d.facets(6):
        for i in range(4):
            tuner = s3d.at(
                s3d.material(s3d.cylinder(f"clover_tuner_{i}", 24, 28), *CHROME),
                x=-56,
                y=-10,
                z=1052 + i * 38,
                ry=90,
            )
            parts.append(tuner)

    return s3d.assembly("inst_guitar_bass_stand", *parts)
