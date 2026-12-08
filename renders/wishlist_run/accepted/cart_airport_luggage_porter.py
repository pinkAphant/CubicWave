"""Chrome airport luggage porter cart seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#CFD6DC")
RUBBER = ("rubber", "#222428")
WHEEL = ("rubber", "#1E2024")


def build():
    parts = []
    # Three rubber wheels (2 rear, 1 front) at z=0
    with s3d.facets(10):
        for name, wx, wy in [
            ("wheel_rear_l", -270, 380),
            ("wheel_rear_r", 270, 380),
            ("wheel_front", 0, -420),
        ]:
            wh = s3d.at(
                s3d.material(s3d.cylinder(name, 180, 48), *WHEEL),
                x=wx,
                y=wy,
                z=90,
                ry=90,
            )
            parts.append(wh)

    # Chrome tubular base frame & sloped bag deck (620 x 1140)
    deck = s3d.at(s3d.material(s3d.box("porter_deck", 580, 1100, 36), *CHROME), z=160)
    parts.append(deck)

    # Front rubber bumper
    bumper = s3d.at(s3d.material(s3d.box("front_bumper", 560, 40, 60), *RUBBER), y=-550, z=180)
    parts.append(bumper)

    # Brake push-bar handle at rear (+Y)
    for side, sx in [("left", -270), ("right", 270)]:
        post = s3d.at(
            s3d.material(s3d.box(f"handle_post_{side}", 36, 36, 860), *CHROME),
            x=sx,
            y=510,
            z=180,
        )
        parts.append(post)

    push_bar = s3d.at(
        s3d.material(s3d.box("brake_push_bar", 580, 40, 40), *CHROME),
        y=510,
        z=1020,
    )
    parts.append(push_bar)

    return s3d.assembly("cart_airport_luggage_porter", *parts)
