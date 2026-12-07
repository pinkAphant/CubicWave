"""Wheeled 12V/24V shop battery starter and charger cart with ammeter, handle, and jumper clamps."""
import sand3d as s3d

YELLOW = ("painted_metal", "#E4B422")
DARK_STEEL = ("painted_metal", "#25282E")
CHROME = ("chrome", "#D2D7DE")
RUBBER = ("rubber", "#1C1E22")
CLAMP_RED = ("plastic", "#C82A24")
CLAMP_BLACK = ("plastic", "#1B1D20")
GAUGE_FACE = ("ceramic", "#F2F0E8")

W, D, H = 420, 440, 920


def build():
    parts = []
    # Rear axle & 2 rear rubber wheels (d=170, w=42) at y=135, z=85 -> bottom at z=0
    with s3d.facets(12):
        axle = s3d.at(s3d.material(s3d.cylinder("rear_axle_rod", 18, 416), *CHROME), x=-208, y=135, z=85, ry=90)
        wheel_l = s3d.at(s3d.material(s3d.cylinder("rear_wheel_left", 170, 42), *RUBBER), x=-210, y=135, z=85, ry=90)
        wheel_r = s3d.at(s3d.material(s3d.cylinder("rear_wheel_right", 170, 42), *RUBBER), x=168, y=135, z=85, ry=90)
        parts.extend([axle, wheel_l, wheel_r])

    # Two front support feet at z=0 .. 52
    for side, fx in (("left", -140), ("right", 140)):
        foot = s3d.at(s3d.material(s3d.box(f"front_foot_{side}", 44, 64, 52), *DARK_STEEL), x=fx, y=-120, z=0)
        parts.append(foot)

    # Lower steel chassis skid plate (z=48..76)
    skid = s3d.at(s3d.material(s3d.box("chassis_base_plate", 360, 320, 28), *DARK_STEEL), x=0, y=-10, z=48)
    parts.append(skid)

    # Bright yellow vertical rectifier housing (z=76 .. 690, 340 x 260 x 614)
    housing = s3d.at(s3d.material(s3d.box("rectifier_housing", 340, 260, 614), *YELLOW), x=0, y=-10, z=76)
    parts.append(housing)

    # Slanted top control hood (z=680..790)
    ctrl_hood = s3d.at(
        s3d.material(s3d.box("control_hood", 332, 240, 96), *DARK_STEEL),
        x=0, y=-14, z=686, rx=-14,
    )
    parts.append(ctrl_hood)

    # Analog ammeter gauge, 2 rotary timer dials, 2 toggle switches on control faceplate
    with s3d.facets(10):
        ammeter = s3d.at(
            s3d.material(s3d.cylinder("ammeter_bezel", 86, 18), *GAUGE_FACE),
            x=-75, y=-120, z=740, rx=76,
        )
        dial_1 = s3d.at(
            s3d.material(s3d.cylinder("rate_selector_dial", 48, 22), *RUBBER),
            x=35, y=-120, z=740, rx=76,
        )
        dial_2 = s3d.at(
            s3d.material(s3d.cylinder("timer_rotary_dial", 48, 22), *RUBBER),
            x=105, y=-120, z=740, rx=76,
        )
        parts.extend([ammeter, dial_1, dial_2])

    for idx, sx in enumerate((35, 95)):
        sw = s3d.at(s3d.material(s3d.box(f"toggle_switch_{idx+1}", 14, 18, 24), *CHROME), x=sx, y=-132, z=704)
        parts.append(sw)

    # Tubular chrome push handle rising at rear (y=116..242, z=566..920)
    with s3d.facets(8):
        for side, hx in (("left", -156), ("right", 156)):
            upright = s3d.at(
                s3d.material(s3d.cylinder(f"handle_upright_{side}", 20, 370), *CHROME),
                x=hx, y=116, z=566, rx=-20,
            )
            parts.append(upright)
        crossbar = s3d.at(
            s3d.material(s3d.cylinder("handle_grip_bar", 24, 336), *RUBBER),
            x=-168, y=236, z=908, ry=90,
        )
        parts.append(crossbar)

    # Twin front clamp holsters + red & black jumper clamps
    for side, cx, col in (("left", -105, CLAMP_RED), ("right", 105, CLAMP_BLACK)):
        holster = s3d.at(s3d.material(s3d.box(f"clamp_holster_{side}", 54, 42, 74), *DARK_STEEL), x=cx, y=-152, z=430)
        clamp = s3d.at(s3d.material(s3d.box(f"jumper_clamp_{side}", 34, 46, 110), *col), x=cx, y=-168, z=450)
        parts.extend([holster, clamp])

    return s3d.assembly("garage_battery_charger_cart", *parts)
