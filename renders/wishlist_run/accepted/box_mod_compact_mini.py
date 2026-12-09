"""Compact pocket mini box mod with recessed fire key and shorty tank."""
import sand3d as s3d

WIDTH = 44
DEPTH = 26
HEIGHT = 102
BODY_H = 72
BATTERY_H = 10
CHROME = ("chrome", "#b8c0c8")
BLUE = ("painted_metal", "#34688c")
CYAN = ("light", "#58e8ff")
GLASS = ("glass", "#d2ecf4")

def build():
    parts = []
    # Main blue painted_metal body (44 x 26 x 72)
    body = s3d.at(s3d.material(s3d.box("mini_mod_body", WIDTH, DEPTH, BODY_H), *BLUE), z=0)
    parts.append(body)

    # Recessed chrome fire key on +Y side (flush at y=13)
    fire_key = s3d.at(s3d.material(s3d.box("mini_mod_fire_key", 12, 10, 10), *CHROME), y=8, z=48)
    parts.append(fire_key)

    # Cyan light strip on -Y side (flush at y=-13)
    light_strip = s3d.at(s3d.material(s3d.box("mini_mod_light_strip", 14, 10, 24), *CYAN), y=-8, z=24)
    parts.append(light_strip)

    # Shorty glass tank + chrome top cap seated on top (z=72..102)
    with s3d.facets(8):
        tank = s3d.at(s3d.material(s3d.cylinder("mini_mod_tank", 24, 22), *GLASS), z=BODY_H)
        top_cap = s3d.at(s3d.material(s3d.cylinder("mini_mod_top_cap", 24, 8), *CHROME), z=BODY_H + 22)
        parts.extend([tank, top_cap])

    return s3d.assembly("box_mod_compact_mini", *parts)
