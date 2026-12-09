"""Roof Gargoyle Rain Spout 480x760x620 mm seated at z=0: gothic plinth mounting a crouching horned gargoyle with folded wings and open channel snout."""
import sand3d as s3d

ROCK = ("rock", "#686C70")
ROCK_DARK = ("rock", "#52565A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.box("plinth_base", 480, 760, 120), *ROCK))
        parts.append(s3d.at(s3d.material(s3d.box("plinth_cap", 420, 680, 60), *ROCK_DARK), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("crouch_body", 260, 340, 220), *ROCK), y=60, z=180))
        parts.append(s3d.at(s3d.material(s3d.box("haunch_l", 90, 200, 160), *ROCK), x=-115, y=80, z=180))
        parts.append(s3d.at(s3d.material(s3d.box("haunch_r", 90, 200, 160), *ROCK), x=115, y=80, z=180))
        parts.append(s3d.at(s3d.material(s3d.box("folded_wing_l", 40, 260, 300), *ROCK_DARK), x=-150, y=80, z=220, rx=-12))
        parts.append(s3d.at(s3d.material(s3d.box("folded_wing_r", 40, 260, 300), *ROCK_DARK), x=150, y=80, z=220, rx=-12))
        parts.append(s3d.at(s3d.material(s3d.box("head", 170, 170, 150), *ROCK), y=-170, z=370))
        parts.append(s3d.at(s3d.material(s3d.wedge("snout_channel", 120, 160, 90), *ROCK), y=-300, z=390))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_l", 60, 130, 0), *ROCK_DARK), x=-60, y=-130, z=490, rx=-20))
        parts.append(s3d.at(s3d.material(s3d.cone("horn_r", 60, 130, 0), *ROCK_DARK), x=60, y=-130, z=490, rx=-20))
        parts.append(s3d.at(s3d.material(s3d.box("front_paw_l", 70, 120, 90), *ROCK), x=-70, y=-250, z=180))
        parts.append(s3d.at(s3d.material(s3d.box("front_paw_r", 70, 120, 90), *ROCK), x=70, y=-250, z=180))
    return s3d.assembly("crypt_gargoyle_rain_spout", *parts)
