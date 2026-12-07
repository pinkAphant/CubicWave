"""Late-90s beige 17-inch CRT computer monitor on swivel base."""
import sand3d as s3d

BEIGE = ("plastic", "#DBD4C2")
BEIGE_REAR = ("plastic", "#CFC7B4")
GLASS = ("glass", "#2A333A")
GREEN = ("light", "#35E068")
DARK = ("plastic", "#3B3F45")


def build():
    # Stationary desk foot base at z=0
    foot_base = s3d.at(
        s3d.material(s3d.box("crt_desk_foot_base", 280, 280, 32), *BEIGE),
        z=0,
    )
    with s3d.facets(12):
        neck = s3d.at(
            s3d.material(s3d.cylinder("crt_swivel_neck", 160, 28), *BEIGE_REAR),
            z=32,
        )

    # Upper CRT body on swivel_base joint
    front_bezel = s3d.at(
        s3d.material(s3d.box("crt_front_bezel", 420, 210, 360), *BEIGE),
        x=0,
        y=-110,
        z=60,
    )
    rear_mid = s3d.at(
        s3d.material(s3d.box("crt_rear_housing_mid", 350, 120, 300), *BEIGE_REAR),
        x=0,
        y=55,
        z=90,
    )
    rear_tail = s3d.at(
        s3d.material(s3d.box("crt_cathode_tail", 220, 100, 210), *BEIGE_REAR),
        x=0,
        y=165,
        z=135,
    )
    screen = s3d.at(
        s3d.material(s3d.box("crt_glass_screen", 340, 16, 260), *GLASS),
        x=0,
        y=-211,
        z=126,
    )
    pwr_btn = s3d.at(
        s3d.material(s3d.box("crt_power_button", 24, 14, 16), *DARK),
        x=126,
        y=-212,
        z=80,
    )
    pwr_led = s3d.at(
        s3d.material(s3d.box("crt_power_led", 10, 14, 10), *GREEN),
        x=156,
        y=-212,
        z=82,
    )
    louver_1 = s3d.at(
        s3d.material(s3d.box("cooling_louver_1", 260, 18, 10), *DARK),
        x=0,
        y=40,
        z=386,
    )
    louver_2 = s3d.at(
        s3d.material(s3d.box("cooling_louver_2", 260, 18, 10), *DARK),
        x=0,
        y=75,
        z=386,
    )

    crt_group = s3d.group(
        "crt_upper_body_group",
        front_bezel,
        rear_mid,
        rear_tail,
        screen,
        pwr_btn,
        pwr_led,
        louver_1,
        louver_2,
    )

    swivel_joint = s3d.joint(
        "swivel_base",
        crt_group,
        on=s3d.bbox(neck, "+Z"),
        kind="revolute",
        axis="Z",
        range=(-35, 35),
    )

    return s3d.assembly("tech_monitor_crt_17", foot_base, neck, swivel_joint)
