"""wall_noodle_bar_3x3 — tiny street-level noodle bar front, no fake door.

A real 1800 x 1200 mm serving opening starts at Z = 1000 and passes through
Y in [-100, +100]. The counter tops out at 1000 mm. Eight angled two-colour
awning slats and a bracket-hung blade sign give the street its PS2 silhouette.
"""
import sand3d as s3d

W, T, H = 3000, 200, 3000
OPEN_W, OPEN_H, OPEN_Z = 1800, 1200, 1000
OPEN_X = -300

WALL = ("concrete", "#C69A72")
COUNTER = ("walnut", "#75402C")
DARK_METAL = ("painted_metal", "#273638")
AWNING_RED = ("painted_metal", "#C4473C")
AWNING_CREAM = ("painted_metal", "#F2D8A7")
SIGN_FACE = ("painted_metal", "#F2D8A7")

PIECE_META = {
    "no_collider": ["awning_red", "awning_cream", "sign_box", "sign_face", "sign_hardware"],
}


def _awning():
    red, cream = [], []
    for i in range(8):
        parts = red if i % 2 == 0 else cream
        name = "awning_red" if i % 2 == 0 else "awning_cream"
        mat = AWNING_RED if i % 2 == 0 else AWNING_CREAM
        slat = s3d.material(
            s3d.at(
                s3d.box(name, 250, 540, 24),
                x=-1175 + i * 250,
                y=-350,
                z=2320,
                rx=18,
                anchor="center",
            ),
            *mat,
        )
        parts.append(slat)
    return (
        s3d.join(red[0], *red[1:]),
        s3d.join(cream[0], *cream[1:]),
    )


def _sign():
    box = s3d.material(
        s3d.at(s3d.box("sign_box", 540, 100, 320), x=1050, y=-480, z=2440),
        *AWNING_RED,
    )
    face = s3d.material(
        s3d.at(s3d.box("sign_face", 460, 12, 240), x=1050, y=-536, z=2480),
        *SIGN_FACE,
    )
    hardware = [
        s3d.material(
            s3d.at(s3d.box("sign_hardware", 24, 24, 160), x=x, y=-480, z=2760),
            *DARK_METAL,
        )
        for x in (900, 1200)
    ]
    hardware.append(s3d.material(
        s3d.at(s3d.box("sign_hardware", 400, 30, 40), x=1050, y=-480, z=2880),
        *DARK_METAL,
    ))
    hardware.append(s3d.material(
        s3d.at(s3d.box("sign_hardware", 40, 440, 40), x=1050, y=-300, z=2880),
        *DARK_METAL,
    ))
    return box, face, s3d.join(hardware[0], *hardware[1:])


def build():
    wall = s3d.material(s3d.box("noodle_wall", W, T, H), *WALL)
    opening = s3d.at(
        s3d.box("serving_opening", OPEN_W, T + 80, OPEN_H),
        x=OPEN_X,
        z=OPEN_Z,
    )
    wall = s3d.cut(wall, opening)

    counter = s3d.material(
        s3d.at(s3d.box("serving_counter", 1960, 360, 60), x=OPEN_X, y=-80, z=940),
        *COUNTER,
    )
    frame_parts = [
        s3d.material(
            s3d.at(s3d.box("serving_frame", 50, 220, OPEN_H), x=x, y=-10, z=OPEN_Z),
            *DARK_METAL,
        )
        for x in (OPEN_X - OPEN_W / 2, OPEN_X + OPEN_W / 2)
    ]
    frame_parts.append(s3d.material(
        s3d.at(
            s3d.box("serving_frame", OPEN_W + 50, 220, 60),
            x=OPEN_X,
            y=-10,
            z=OPEN_Z + OPEN_H,
        ),
        *DARK_METAL,
    ))
    frame = s3d.join(frame_parts[0], *frame_parts[1:])
    awning_red, awning_cream = _awning()
    sign_box, sign_face, sign_hardware = _sign()

    return s3d.assembly(
        "wall_noodle_bar_3x3",
        wall,
        counter,
        frame,
        awning_red,
        awning_cream,
        sign_box,
        sign_face,
        sign_hardware,
    )


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_noodle_bar_3x3.glb")
