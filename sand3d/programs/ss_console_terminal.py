"""ss_console_terminal — bridge console, 1400 x 700 x 1200 mm.

Chalk body: full-depth base (z 0..800) carrying a three-step deck that rises
toward +Y (950 / 1050 / 1200 mm) plus a buried back riser. Slate screen
backing (1040x40x640, 2 mm reveal off the base front) with the 1000x12x600
teal ScreenPlane recessed 26 mm into a cut window; slate keypad recessed into
the deck's front face.
"""
import sand3d as s3d

CHALK = ("painted_metal", "#DCE2DD")
SLATE = ("painted_metal", "#23282D")

PIECE_META = {"no_collider": ["ScreenPlane"]}


def build():
    # chalk body: base + three deck steps rising toward +Y + back riser
    body = s3d.material(s3d.box("console_body", 1400, 700, 800),
                        *CHALK, roughness=0.9)
    body = s3d.join(
        body,
        s3d.material(s3d.at(s3d.box("deck_step_back", 1400, 150, 400), y=275, z=800), *CHALK, roughness=0.9),
        s3d.material(s3d.at(s3d.box("deck_step_mid", 1400, 150, 250), y=125, z=800), *CHALK, roughness=0.9),
        s3d.material(s3d.at(s3d.box("deck_step_front", 1400, 150, 150), y=-25, z=800), *CHALK, roughness=0.9),
        s3d.material(s3d.at(s3d.box("back_riser", 1400, 80, 400), y=310, z=800), *CHALK, roughness=0.9),
    )
    # keypad pocket recessed into the deck's front face (front step face at y=-100)
    body = s3d.cut(body, s3d.at(s3d.box("keypad_pocket", 404, 12, 44), y=-96, z=853))

    # slate screen backing, 2 mm reveal off the base front, cut screen window
    backing = s3d.material(
        s3d.at(s3d.box("console_backing", 1040, 40, 640), y=-328, z=560), *SLATE)
    backing = s3d.cut(backing,
                      s3d.at(s3d.box("screen_window", 1008, 32, 608), y=-334, z=576))

    # teal emissive screen, flush inside the envelope at y in [-322, -310]
    screen = s3d.material(
        s3d.at(s3d.box("ScreenPlane", 1000, 12, 600), y=-316, z=580),
        "light", "#17d6c6", emission=0.9)

    # slate keypad seated 2 mm proud of the pocket floor, 8 mm inside the deck face
    keypad = s3d.material(
        s3d.at(s3d.box("console_keypad", 400, 60, 40), y=-62, z=855), *SLATE)

    return s3d.assembly("ss_console_terminal", body, backing, screen, keypad)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/ss_console_terminal.glb")
