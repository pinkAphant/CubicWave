"""Vehicle-lane keycard swipe and intercom bollard."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
RUBBER = ("rubber", "#222426")
DARK = ("plastic", "#24262A")
LED = ("light", "#44DD66")

WIDTH = 280
DEPTH = 280
HEIGHT = 1150


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bollard_base", 280, 40), *YELLOW), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bollard_post", 180, 1020), *YELLOW), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_collar", 220, 90), *RUBBER), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 200, 40), *YELLOW), z=1060))
        parts.append(s3d.at(s3d.material(s3d.cylinder("access_led", 40, 20), *LED), y=-90, z=980, rx=90))

    parts.append(s3d.at(s3d.material(s3d.box("reader_face", 140, 40, 220), *DARK), y=-90, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("card_slot", 90, 16, 20), *LED), y=-110, z=880))
    return s3d.assembly("security_keycard_bollard", *parts)
