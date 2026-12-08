"""Boxy snow-dump Zamboni ice-resurfacer with studded tires and squeegee sled."""
import sand3d as s3d

BLUE = ("painted_metal", "#2E5896")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#343A40")
CHROME = ("chrome", "#D0D6DC")
GLASS = ("glass", "#B8DCEF")
HEADLAMP = ("light", "#FFE45E")

W, D, H = 2080, 4120, 2140


def build():
    parts = []
    # 4 studded rubber tires (d=620, w=220) at z=0..620
    with s3d.facets(12):
        for side, sx in [("left", -1), ("right", 1)]:
            for pos, sy in [("front", -1), ("rear", 1)]:
                tire = s3d.at(
                    s3d.material(s3d.cylinder(f"tire_{side}_{pos}", 620, 220), *RUBBER),
                    x=sx * 930,
                    y=sy * 1280,
                    z=310,
                    ry=90,
                )
                parts.append(tire)

    # Boxy painted_metal snow-dump hopper body (2080 x 2800 x 1120 at z=420..1540)
    hopper = s3d.at(s3d.material(s3d.box("zamboni_hopper_body", 2080, 2800, 1120), *BLUE), y=460, z=420)
    parts.append(hopper)

    # Front conditioner squeegee sled (z=0..120) + angled steel blade
    sled = s3d.at(s3d.material(s3d.box("squeegee_sled", 2080, 320, 120), *STEEL), y=-1900, z=0)
    blade = s3d.at(s3d.material(s3d.box("squeegee_blade", 2040, 40, 220), *CHROME), y=-2040, z=40)
    parts.extend([sled, blade])

    # High rear driver seat + steering column + windshield
    seat_base = s3d.at(s3d.material(s3d.box("driver_seat_base", 560, 520, 120), *RUBBER), y=1180, z=1540)
    seat_back = s3d.at(s3d.material(s3d.box("driver_seat_back", 560, 120, 600), *RUBBER), y=1420, z=1540)
    windshield = s3d.at(s3d.material(s3d.box("driver_windshield", 1480, 30, 480), *GLASS), y=620, z=1540)
    parts.extend([seat_base, seat_back, windshield])

    # Overhead exhaust pipe rising to z=2140
    with s3d.facets(12):
        exhaust = s3d.at(
            s3d.material(s3d.cylinder("exhaust_pipe", 110, 600), *STEEL),
            x=740,
            y=1180,
            z=1540,
        )
        parts.append(exhaust)

    # Front headlights
    for side, sx in [("left", -1), ("right", 1)]:
        lamp = s3d.at(s3d.material(s3d.box(f"headlamp_{side}", 180, 60, 140), *HEADLAMP), x=sx * 780, y=-950, z=1280)
        parts.append(lamp)

    return s3d.assembly("utility_ice_rink_zamboni", *parts)
