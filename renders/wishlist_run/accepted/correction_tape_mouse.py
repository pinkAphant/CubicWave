"""Translucent blue teardrop correction-tape dispenser mouse with twin reels."""
import sand3d as s3d

BLUE = ("plastic", "#42A8E0")
WHITE = ("plastic", "#F4F4F0")
DARK = ("plastic", "#2A2E34")


def build():
    parts = []
    # Teardrop translucent body (88 x 44 x 18)
    with s3d.facets(8):
        body = s3d.at(
            s3d.material(s3d.cylinder("dispenser_body", 44, 88), *BLUE),
            y=0,
            z=11,
            ry=90,
        )
        parts.append(body)

    # Twin white tape reels visible on top
    with s3d.facets(6):
        for rx in (-14, 14):
            reel = s3d.at(
                s3d.material(s3d.cylinder(f"tape_reel_{rx}", 24, 10), *WHITE),
                x=rx,
                y=0,
                z=12,
            )
            parts.append(reel)

    # Protruding applicator tip at -X
    tip = s3d.at(
        s3d.material(s3d.wedge("applicator_tip", 14, 16, 10), *DARK),
        x=-44,
        y=0,
        z=6,
    )
    parts.append(tip)

    return s3d.assembly("correction_tape_mouse", *parts)
