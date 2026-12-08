"""Open-top F1 butterfly steering yoke with alcantara grips, shift LEDs, and rotary dials."""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
ALCANTARA = ("velvet", "#2C3036")
LED_GREEN = ("light", "#48FF68")
LED_RED = ("light", "#FF3B30")
DIAL = ("aluminium", "#B8C0C8")

W, D, H = 300, 110, 190


def build():
    parts = []
    # Central hub spine seated at z=0 (110 mm deep)
    hub = s3d.at(s3d.material(s3d.box("yoke_center_hub", 110, 110, 110), *PLASTIC), z=0)
    parts.append(hub)

    # Twin swept butterfly wings + alcantara grips reaching z=190
    for side, sx in [("left", -1), ("right", 1)]:
        wing = s3d.at(
            s3d.material(s3d.box(f"yoke_wing_{side}", 110, 24, 110), *PLASTIC),
            x=sx * 95,
            y=0,
            z=80,
        )
        grip = s3d.at(
            s3d.material(s3d.box(f"alcantara_grip_{side}", 110, 30, 110), *ALCANTARA),
            x=sx * 95,
            y=0,
            z=80,
        )
        parts.extend([wing, grip])

    # Top shift LED bar reaching z=190
    with s3d.facets(8):
        for i in range(5):
            lx = -40 + i * 20
            mat = LED_GREEN if i < 3 else LED_RED
            led = s3d.at(s3d.material(s3d.cylinder(f"shift_led_{i}", 10, 10), *mat), x=lx, y=-50, z=180)
            parts.append(led)

    # Rotary dials on hub front face
    with s3d.facets(10):
        for i, dx in enumerate([-28, 0, 28]):
            dial = s3d.at(
                s3d.material(s3d.cylinder(f"rotary_dial_{i}", 20, 14), *DIAL),
                x=dx,
                y=-48,
                z=55,
                rx=90,
            )
            parts.append(dial)

    return s3d.assembly("part_f1_racing_steering_yoke", *parts)
