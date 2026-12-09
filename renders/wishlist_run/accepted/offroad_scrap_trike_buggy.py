"""Wasteland reverse-trike scrap buggy with twin front wheels and wide rear tire."""
import sand3d as s3d

STEEL = ("steel", "#5C4434")
RUST = ("painted_metal", "#7A4228")
RUBBER = ("rubber", "#1E2024")
SEAT = ("leather", "#5E3A24")
ENGINE = ("brushed_steel", "#707880")

WHEEL_D = 620
WHEEL_W = 180
REAR_D = 720
REAR_W = 320


def _wheel(name_prefix, cx, cy, dia, width, rim_mat):
    with s3d.facets(12):
        tire = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_tire", dia, width), *RUBBER),
            x=cx - width // 2,
            y=cy,
            z=dia // 2,
            ry=90,
        )
        rim = s3d.at(
            s3d.material(s3d.cylinder(f"{name_prefix}_rim", int(dia * 0.58), width + 16), *rim_mat),
            x=cx - (width + 16) // 2,
            y=cy,
            z=dia // 2,
            ry=90,
        )
    return [tire, rim]


def build():
    parts = []
    # Welded steel girder chassis (z=160..240)
    chassis = s3d.at(s3d.material(s3d.box("buggy_chassis", 420, 1680, 80), *STEEL), x=0, y=0, z=160)
    parts.append(chassis)

    # Twin front wheels + front axle
    for side, wx in [("left", -680), ("right", 680)]:
        parts.extend(_wheel(f"front_{side}", wx, 620, WHEEL_D, WHEEL_W, STEEL))
    front_axle = s3d.at(s3d.material(s3d.box("front_axle", 1360, 60, 60), *STEEL), x=0, y=620, z=280)
    parts.append(front_axle)

    # Wide single rear tire + rear axle
    parts.extend(_wheel("rear", 0, -620, REAR_D, REAR_W, RUST))
    rear_axle = s3d.at(s3d.material(s3d.box("rear_axle", 420, 70, 70), *STEEL), x=0, y=-620, z=320)
    parts.append(rear_axle)

    # Central tractor seat
    seat_base = s3d.at(s3d.material(s3d.box("tractor_seat_base", 420, 420, 90), *SEAT), x=0, y=-120, z=240)
    seat_back = s3d.at(s3d.material(s3d.box("tractor_seat_back", 420, 90, 480), *SEAT), x=0, y=-320, z=330)
    parts.extend([seat_base, seat_back])

    # Exposed engine block + exhaust pipe
    engine = s3d.at(s3d.material(s3d.box("exposed_engine", 340, 380, 280), *ENGINE), x=0, y=340, z=240)
    with s3d.facets(8):
        exhaust = s3d.at(
            s3d.material(s3d.cylinder("exhaust_pipe", 76, 560), *RUST),
            x=220,
            y=180,
            z=420,
        )
    parts.extend([engine, exhaust])

    # Steering column + wheel
    with s3d.facets(8):
        col = s3d.at(
            s3d.material(s3d.cylinder("steering_column", 48, 460), *STEEL),
            x=0,
            y=320,
            z=240,
            rx=-20,
        )
        sw = s3d.at(
            s3d.material(s3d.torus("steering_wheel", 260, 32), *RUST),
            x=0,
            y=180,
            z=680,
            rx=-20,
        )
    parts.extend([col, sw])

    return s3d.assembly("offroad_scrap_trike_buggy", *parts)
