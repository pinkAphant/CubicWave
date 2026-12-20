"""Vehicle-lane keycard swipe and intercom bollard."""
import sand3d as s3d

YELLOW = ("painted_metal", "#D4A624")
RUBBER = ("rubber", "#222426")
DARK = ("plastic", "#24262A")
GREEN = ("light", "#44DD66")

WIDTH = 280
DEPTH = 280
HEIGHT = 1150


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bollard_base", 280, 40), *YELLOW), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bollard_post", 220, 1020), *YELLOW), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bumper_collar", 260, 100), *RUBBER), z=420))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_cap", 240, 90), *YELLOW), z=1060))
    parts.append(s3d.at(s3d.material(s3d.box("card_reader_face", 160, 40, 220), *DARK), y=-115, z=820))
    parts.append(s3d.at(s3d.material(s3d.box("card_slot", 110, 12, 24), *RUBBER), y=-134, z=940))
    parts.append(s3d.at(s3d.material(s3d.box("keypad", 110, 12, 90), *RUBBER), y=-134, z=830))
    parts.append(s3d.at(s3d.material(s3d.box("access_led", 100, 12, 24), *GREEN), y=-134, z=990))
    return s3d.assembly("security_keycard_bollard", *parts)
