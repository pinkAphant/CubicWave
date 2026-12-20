"""Guitar talkbox effect pedal with coiled clear surgical mouth tube."""
import sand3d as s3d

BLUE = ("painted_metal", "#2A68C8")
CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#E6F4FA")
BLACK = ("plastic", "#22252A")


def build():
    parts = []
    # Stomp chassis (160 x 180 x 48 at z=0)
    chassis = s3d.at(s3d.material(s3d.box("stomp_chassis", 160, 180, 48), *BLUE), z=0)
    parts.append(chassis)

    # 3 knobs + chrome footswitch
    with s3d.facets(8):
        for kx in (-48, 0, 48):
            knob = s3d.at(s3d.material(s3d.cylinder(f"knob_{kx}", 24, 20), *BLACK), x=kx, y=48, z=48)
            parts.append(knob)
    switch = s3d.at(s3d.material(s3d.box("footswitch", 22, 26, 18), *CHROME), y=-52, z=48)
    parts.append(switch)

    # Coiled clear surgical mouth tube rising to z=240
    with s3d.facets(8):
        tube_base = s3d.at(s3d.material(s3d.cylinder("tube_coil", 28, 120), *GLASS), x=54, y=-40, z=48)
        tube_top = s3d.at(s3d.material(s3d.cylinder("tube_mouthpiece", 34, 72), *GLASS), x=54, y=-40, z=168)
        parts.extend([tube_base, tube_top])

    return s3d.assembly("hobby_talkbox_tube_pedal", *parts)
