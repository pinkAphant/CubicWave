"""Wheeled solar-charging battery hand-cart with tilted overhead solar panel."""
import sand3d as s3d

STEEL = ("steel", "#52565C")
BATTERY = ("plastic", "#26282C")
SOLAR = ("glass", "#1E324A")
ALU = ("aluminium", "#A6ACB4")


def build():
    parts = []
    # Two-wheel tubular steel sack-truck chassis (1150 x 820 x 1180)
    with s3d.facets(12):
        for side, wx in [("left", -525), ("right", 525)]:
            wheel = s3d.at(
                s3d.material(s3d.cylinder(f"chassis_wheel_{side}", 260, 56), *STEEL),
                x=wx,
                y=0,
                z=130,
                ry=90,
            )
            parts.append(wheel)

    axle = s3d.at(s3d.material(s3d.cylinder("chassis_axle", 36, 1050), *STEEL), x=-525, y=0, z=130, ry=90)
    deck = s3d.at(s3d.material(s3d.box("chassis_deck", 980, 720, 36), *STEEL), x=0, y=0, z=220)
    parts.extend([axle, deck])

    # Two 12V deep-cycle batteries + inverter box
    for idx, bx in enumerate([-260, 20], 1):
        parts.append(
            s3d.at(s3d.material(s3d.box(f"deep_cycle_battery_{idx}", 380, 520, 260), *BATTERY), x=bx, y=0, z=256)
        )
    parts.append(s3d.at(s3d.material(s3d.box("inverter_box", 220, 420, 240), *ALU), x=340, y=0, z=256))

    # Overhead support posts + tilted solar panel (top at z=1180)
    for side, px in [("left", -440), ("right", 440)]:
        parts.append(
            s3d.at(s3d.material(s3d.box(f"solar_post_{side}", 44, 44, 620), *STEEL), x=px, y=220, z=256)
        )

    panel_frame = s3d.at(s3d.material(s3d.box("solar_panel_frame", 1150, 820, 36), *ALU), x=0, y=0, z=860, rx=-16)
    panel_glass = s3d.at(s3d.material(s3d.box("solar_panel_glass", 1110, 780, 20), *SOLAR), x=0, y=0, z=886, rx=-16)
    parts.extend([panel_frame, panel_glass])

    return s3d.assembly("wind_solar_battery_cart", *parts)
