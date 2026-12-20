"""Roof Gargoyle Rain Spout 480x760x620 mm seated at z=0: gothic plinth mounting a crouching horned gargoyle with folded wings and open channel snout."""
import sand3d as s3d

ROCK = ("rock", "#686C70")
ROCK_D = ("rock", "#52565A")


def build():
    parts = []
    # Gothic plinth seated at z=0
    parts.append(s3d.material(s3d.box("plinth_base", 480, 760, 120), *ROCK_D))
    parts.append(s3d.at(s3d.material(s3d.box("plinth_cap", 420, 700, 80), *ROCK), z=120))

    # Crouching gargoyle body
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("crouched_body", 340), *ROCK), y=60, z=180))
        parts.append(s3d.at(s3d.material(s3d.sphere("haunch_l", 180), *ROCK), x=-130, y=100, z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("haunch_r", 180), *ROCK), x=130, y=100, z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("head", 200), *ROCK), y=-140, z=340))
        parts.append(s3d.at(s3d.material(s3d.cone("snout", 130, 160, d2=60), *ROCK), y=-220, z=400, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_l", 70, 140, d2=10), *ROCK_D), x=-70, y=-100, z=480, rx=-20))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_r", 70, 140, d2=10), *ROCK_D), x=70, y=-100, z=480, rx=-20))
        parts.append(s3d.at(s3d.material(s3d.cone("wing_l", 200, 380, d2=20), *ROCK_D), x=-150, y=120, z=240, rx=-15, ry=20))
        parts.append(s3d.at(s3d.material(s3d.cone("wing_r", 200, 380, d2=20), *ROCK_D), x=150, y=120, z=240, rx=-15, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.torus("tail_curl", 160, 40), *ROCK), y=240, z=260, rx=90))

    return s3d.assembly("crypt_gargoyle_rain_spout", *parts)
