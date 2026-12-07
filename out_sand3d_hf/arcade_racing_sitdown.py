"""Sit-down deluxe arcade racing driver cabinet with bucket seat and steering wheel."""
import sand3d as s3d

STEEL = ("steel", "#262A30")
RED = ("glossy_plastic", "#D62E28")
CYAN = ("light", "#48C6FF")
MARQUEE = ("light", "#FFE45E")
RUBBER = ("rubber", "#1D1F22")
CHROME = ("chrome", "#CFD6DC")


def build():
    deck = s3d.at(s3d.material(s3d.box("racing_deck_base", 880, 1680, 100), *STEEL), z=0)

    seat_base = s3d.at(s3d.material(s3d.box("seat_pod_base", 580, 560, 240), *RED), y=440, z=100)
    seat_back = s3d.at(s3d.material(s3d.box("seat_backrest", 540, 140, 740), *RED), y=580, z=320, rx=-10)
    wing_l = s3d.at(s3d.material(s3d.box("speaker_wing_l", 80, 240, 320), *RED), x=-290, y=680, z=780)
    wing_r = s3d.at(s3d.material(s3d.box("speaker_wing_r", 80, 240, 320), *RED), x=290, y=680, z=780)

    tower_base = s3d.at(s3d.material(s3d.box("monitor_tower_base", 860, 620, 760), *STEEL), y=-500, z=100)
    tower_hood = s3d.at(s3d.material(s3d.box("monitor_hood", 860, 540, 660), *RED), y=-520, z=860)
    marquee_hdr = s3d.at(s3d.material(s3d.box("marquee_header", 820, 320, 220), *RED), y=-460, z=1520)
    marquee_lit = s3d.at(s3d.material(s3d.box("marquee_backlit", 740, 20, 160), *MARQUEE), y=-296, z=1550)
    crt_screen = s3d.at(s3d.material(s3d.box("crt_cyan_screen", 700, 24, 500), *CYAN), y=-246, z=930)

    gas_pedal = s3d.at(s3d.material(s3d.box("gas_pedal", 70, 180, 32), *CHROME), x=90, y=-180, z=130, rx=-32)
    brake_pedal = s3d.at(s3d.material(s3d.box("brake_pedal", 90, 150, 32), *CHROME), x=-70, y=-180, z=130, rx=-32)
    shifter_pod = s3d.at(s3d.material(s3d.box("shifter_console", 120, 240, 340), *STEEL), x=320, y=20, z=100)
    shifter_stick = s3d.at(s3d.material(s3d.box("shifter_stick", 22, 22, 160), *CHROME), x=320, y=20, z=440)

    parts = [
        deck, seat_base, seat_back, wing_l, wing_r,
        tower_base, tower_hood, marquee_hdr, marquee_lit, crt_screen,
        gas_pedal, brake_pedal, shifter_pod, shifter_stick,
    ]

    col = s3d.at(s3d.material(s3d.box("steering_column", 80, 140, 80), *STEEL), y=-140, z=760)
    parts.append(col)
    with s3d.facets(12):
        rim = s3d.at(s3d.material(s3d.torus("steering_wheel_rim", 270, 32), *RUBBER), y=-60, z=800, rx=90)
        hub = s3d.at(s3d.material(s3d.cylinder("steering_hub", 72, 48), *STEEL), y=-40, z=800, rx=90)
    spoke_1 = s3d.at(s3d.material(s3d.box("wheel_spoke_h", 260, 18, 32), *STEEL), y=-60, z=784)
    spoke_2 = s3d.at(s3d.material(s3d.box("wheel_spoke_v", 32, 18, 130), *STEEL), y=-60, z=670)
    wheel_group = s3d.group("steering_wheel_group", rim, hub, spoke_1, spoke_2)

    s3d.joint("wheel_steer", wheel_group, on=s3d.bbox(col, "+Y+Z"), kind="revolute", axis="Y", range=(-135, 135))

    return s3d.assembly("arcade_racing_sitdown", *parts, wheel_group)
