"""Compact handheld luggage scale with T-grip and S-hook."""
import sand3d as s3d

BODY = ("plastic", "#2C3038")
FACE = ("plastic", "#F4F2EA")
CHROME = ("chrome", "#D4DAE0")


def build():
    parts = []
    # Bottom S-hook seated at z=0
    with s3d.facets(8):
        hook = s3d.at(s3d.material(s3d.torus("s_hook", 24, 10), *CHROME), z=12, ry=90)
        parts.append(hook)
    parts.append(s3d.at(s3d.material(s3d.box("hook_stem", 10, 10, 22), *CHROME), z=20))
    # Main body
    parts.append(s3d.at(s3d.material(s3d.box("scale_body", 58, 24, 64), *BODY), z=38))
    with s3d.facets(12):
        dial = s3d.at(s3d.material(s3d.cylinder("dial_face", 48, 10), *FACE), y=-12, z=70, rx=90)
        parts.append(dial)
    # Top T-grip handle
    parts.append(s3d.at(s3d.material(s3d.box("handle_stem", 14, 14, 20), *BODY), z=102))
    parts.append(s3d.at(s3d.material(s3d.box("handle_grip", 58, 18, 16), *BODY), z=122))
    return s3d.assembly("luggage_scale_analog_hook", *parts)
