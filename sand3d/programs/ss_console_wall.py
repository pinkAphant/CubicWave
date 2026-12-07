"""ss_console_wall: 600 x 150 x 900 wall console, 15 kg dynamic prop.

console_body (chalk, 600 x 90 x 700, y in [-15, +75]) carries the mass;
console_top (slate, 600 x 90 x 200) bands it to the full 900 height. The proud
front stack defines the envelope front: console_tray (slate keyboard shelf,
560 x 60 x 30, proud 60, z 100..130) reaches y -75 and console_screen (light
teal #17d6c6, 520 x 14 x 420, proud 14, z 180..600, no_collider) rides the body
front. Stacked bands, no cuts.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
SCREEN = ("light", "#17d6c6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "console_body",
    "mass_kg": {"console_body": 15.0},
    "root_extras": {
        "propRole": "wall_console",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["console_screen"],
}


def build():
    body = s3d.material(
        s3d.at(s3d.box("console_body", 600, 90, 700), y=30, z=0), *CHALK, roughness=0.9
    )
    top = s3d.material(
        s3d.at(s3d.box("console_top", 600, 90, 200), y=30, z=700), *SLATE
    )
    screen = s3d.material(
        s3d.at(s3d.box("console_screen", 520, 14, 420), y=-22, z=180),
        *SCREEN, emission=0.9,
    )
    tray = s3d.material(
        s3d.at(s3d.box("console_tray", 560, 60, 30), y=-45, z=100), *SLATE
    )
    return s3d.assembly("ss_console_wall", body, top, screen, tray)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_console_wall_0.6x0.15x0.9.glb")
