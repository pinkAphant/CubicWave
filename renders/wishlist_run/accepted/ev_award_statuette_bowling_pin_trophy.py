"""Stylized low-poly bowling pin trophy with double-tiered marble base."""
import sand3d as s3d

MARBLE = ("marble", "#DCD8D0")
BRASS = ("brass", "#D8AE42")
DARK = ("plastic", "#1C1E22")


def build():
    parts = []
    with s3d.facets(12):
        # Double-tiered marble base seated at z=0
        base1 = s3d.at(s3d.material(s3d.cylinder("marble_base_lower", 280, 48), *MARBLE), z=0)
        base2 = s3d.at(s3d.material(s3d.cylinder("marble_base_upper", 210, 40), *MARBLE), z=48)
        parts.extend([base1, base2])

        # Stylized brass bowling pin (z=88..420)
        pin_profile = s3d.poly([
            (0, 88),
            (62, 88),
            (76, 140),
            (68, 210),
            (38, 270),
            (32, 310),
            (54, 350),
            (56, 390),
            (36, 420),
            (0, 420),
        ])
        pin = s3d.at(s3d.material(s3d.revolve("brass_bowling_pin", pin_profile, angle=360), *BRASS), z=0)
        parts.append(pin)

        # Miniature dark bowling ball resting on the pin's neck
        ball = s3d.at(s3d.material(s3d.sphere("mini_bowling_ball", 76), *DARK), x=48, y=0, z=290)
        parts.append(ball)

    return s3d.assembly("ev_award_statuette_bowling_pin_trophy", *parts)
