"""Open-top F1-style butterfly steering yoke with shift LEDs and rotary dials."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
ALCANTARA = ("velvet", "#2C3036")
LED_GREEN = ("light", "#48FF68")
LED_RED = ("light", "#FF3B30")
DIAL = ("aluminium", "#B8C0C8")

WIDTH = 300
DEPTH = 110
HEIGHT = 190


def build():
    parts = []
    # Central vertical spine seated at z=0
    spine = s3d.at(s3d.material(s3d.box("yoke_spine", 44, 24, 170), *PLASTIC), y=24, z=0)
    hub = s3d.at(s3d.material(s3d.box("yoke_center_hub", 110, 34, 76), *PLASTIC), y=12, z=56)
    bridge = s3d.at(s3d.material(s3d.box("yoke_top_bridge", 180, 28, 24), *PLASTIC), y=14, z=166)
    parts.extend([spine, hub, bridge])

    # Left & right butterfly arms + alcantara grips
    with s3d.facets(8):
        for side, sx in [("left", -1), ("right", 1)]:
            arm = s3d.at(
                s3d.material(s3d.box(f"yoke_arm_{side}", 84, 24, 34), *PLASTIC),
                x=sx * 86,
                y=14,
                z=94,
            )
            grip = s3d.at(
                s3d.material(s3d.cylinder(f"alcantara_grip_{side}", 44, 110), *ALCANTARA),
                x=sx * 128,
                y=14,
                z=76,
            )
            parts.extend([arm, grip])

    # Shift LED bar on top bridge (z=190)
    for idx in range(7):
        lx = -72 + idx * 24
        mat = LED_RED if idx >= 5 else LED_GREEN
        led = s3d.at(s3d.material(s3d.box(f"shift_led_{idx}", 14, 10, 10), *mat), x=lx, y=-2, z=180)
        parts.append(led)

    # Twin rotary dials on center hub
    with s3d.facets(10):
        for side, sx in [("left", -1), ("right", 1)]:
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"rotary_dial_{side}", 24, 18), *DIAL),
                x=sx * 34,
                y=-4,
                z=106,
            )
            parts.append(dial)

    return s3d.assembly("part_f1_racing_steering_yoke", *parts)
