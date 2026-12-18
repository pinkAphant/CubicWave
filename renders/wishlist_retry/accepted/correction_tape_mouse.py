"""Translucent blue teardrop correction-tape dispenser mouse with twin reels."""
import sand3d as s3d

BLUE = ("plastic", "#42A8E0")
WHITE = ("plastic", "#F4F6F8")
DARK = ("plastic", "#2A2E34")


def build():
    parts = []
    # Teardrop translucent blue body (88 x 44 x 18)
    body = s3d.at(s3d.material(s3d.box("tape_mouse_body", 88, 44, 18), *BLUE), z=0)
    parts.append(body)

    # Twin white tape reels visible on top
    with s3d.facets(8):
        for i, rx in enumerate((-16, 16)):
            reel = s3d.at(
                s3d.material(s3d.cylinder(f"tape_reel_{i}", 24, 10), *WHITE),
                x=rx,
                z=12,
            )
            parts.append(reel)

    # Protruding applicator tip at front (-X)
    tip = s3d.at(s3d.material(s3d.wedge("applicator_tip", 14, 16, 10), *DARK), x=-44, z=4)
    parts.append(tip)

    return s3d.assembly("correction_tape_mouse", *parts)
