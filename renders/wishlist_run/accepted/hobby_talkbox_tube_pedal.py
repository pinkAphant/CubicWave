"""Guitar talkbox effect pedal with coiled clear surgical mouth tube."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A68C8")
CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#E6F4FA")
BLACK = ("plastic", "#1E2025")


def build():
    parts = []
    # Stomp chassis (160 x 180 x 48)
    chassis = s3d.at(s3d.material(s3d.box("stomp_chassis", 160, 180, 48), *BLUE), z=0)
    parts.append(chassis)

    # 3 knobs along back edge
    with s3d.facets(8):
        for i, kx in enumerate((-48, 0, 48)):
            knob = s3d.at(s3d.material(s3d.cylinder(f"knob_{i}", 24, 22), *BLACK), x=kx, y=62, z=48)
            parts.append(knob)

    # Chrome footswitch
    switch = s3d.at(s3d.material(s3d.box("footswitch", 18, 24, 16), *CHROME), x=0, y=-52, z=48)
    parts.append(switch)

    # Coiled clear surgical mouth tube rising from rear-right corner
    with s3d.facets(8):
        tube_pts = [
            (52, 68, 48),
            (52, 68, 110),
            (52, 68, 175),
            (52, 40, 215),
            (52, -10, 232),
            (52, -55, 220),
        ]
        tube = s3d.wire("mouth_tube", tube_pts, 18)
        parts.append(s3d.material(tube, *GLASS))

    return s3d.assembly("hobby_talkbox_tube_pedal", *parts)
