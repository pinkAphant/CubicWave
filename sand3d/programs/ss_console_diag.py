"""ss_console_diag: 600 x 500 x 1100 upright diagnostic pillar, 48 kg dynamic prop.

console_body (chalk, 600 x 470 x 900, y in [-220, +250]) carries the mass. The
proud front stack defines the envelope front: console_keypad (slate, 300 x 30 x
120, proud 30 of the body front, z 360..480) reaches y -250 and console_screen
(light teal #17d6c6, 460 x 16 x 300, proud 16, z 480..780, no_collider) rides
the same front plane band. console_top (slate, 600 x 200 x 200, 8 mm chamfered
top) caps the pillar back-flush at y +250, z 900..1100. Stacked full-thickness
bands, no cuts, no s3d.cylinder.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")
SCREEN = ("light", "#17d6c6")

PIECE_META = {
    "dynamic_root": True,
    "root_node": "console_body",
    "mass_kg": {"console_body": 48.0},
    "root_extras": {
        "propRole": "diagnostic_console",
        "socketType": "prop",
        "contactDots": [],
    },
    "no_collider": ["console_screen"],
}


def build():
    body = s3d.material(
        s3d.at(s3d.box("console_body", 600, 470, 900), y=15, z=0), *CHALK, roughness=0.9
    )
    top = s3d.material(
        s3d.at(s3d.chamfer(s3d.box("console_top", 600, 200, 200), 8, "top side"),
               y=150, z=900),
        *SLATE,
    )
    keypad = s3d.material(
        s3d.at(s3d.box("console_keypad", 300, 30, 120), y=-235, z=360), *SLATE
    )
    screen = s3d.material(
        s3d.at(s3d.box("console_screen", 460, 16, 300), y=-228, z=480),
        *SCREEN, emission=0.9,
    )
    return s3d.assembly("ss_console_diag", body, top, keypad, screen)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_console_diag_0.6x0.5x1.1.glb")
