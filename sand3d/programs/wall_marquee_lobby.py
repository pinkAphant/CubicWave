"""Dreamcast tower marquee lobby entrance: 1800 x 2100 portal with neon canopy.

3000 x 700 x 3000 wall module (Y in [-600, +100], Y_max = +100 interior flush).
Walkthrough doorframe (panel_left, panel_right, lintel) under a 500 mm cantilevered
marquee canopy with glowing cream billboard, chrome speedlines, and pink neon rail.
"""
import sand3d as s3d

W, H, T = 3000, 3000, 200
OW, OH = 1800, 2100
FRAME_MAT = ("painted_metal", "#202736")
CANOPY_MAT = ("painted_metal", "#2a3142")
GLOW_MAT = ("light", "#fff2d6")
NEON_MAT = ("light", "#ff2d95")

PIECE_META = {"no_collider": ["marquee_glow", "chrome_speedlines", "neon_trim"]}


def build():
    side = (W - OW) / 2
    panel_left = s3d.material(
        s3d.at(s3d.box("panel_left", side, T, H), x=-(W / 2 - side / 2), y=0, z=0),
        *FRAME_MAT,
    )
    panel_right = s3d.material(
        s3d.at(s3d.box("panel_right", side, T, H), x=+(W / 2 - side / 2), y=0, z=0),
        *FRAME_MAT,
    )
    lintel = s3d.material(
        s3d.at(s3d.box("lintel", OW, T, H - OH), y=0, z=OH),
        *FRAME_MAT,
    )

    marquee_box = s3d.material(
        s3d.at(s3d.box("marquee_box", 2800, 490, 440), y=-345, z=2120),
        *CANOPY_MAT,
    )
    marquee_glow = s3d.material(
        s3d.at(s3d.box("marquee_glow", 2560, 10, 300), y=-595, z=2190),
        *GLOW_MAT, emission=1.2,
    )

    rails = []
    for idx, rz in enumerate((2140, 2512)):
        front = s3d.material(
            s3d.at(s3d.box("chrome_speedlines" if idx == 0 else f"speed_f_{idx}",
                           2840, 10, 28), y=-595, z=rz),
            "chrome",
        )
        rails.append(front)
        for sx in (-1410, 1410):
            side_bar = s3d.material(
                s3d.at(s3d.box(f"speed_s_{idx}_{sx}", 20, 492, 28),
                       x=sx, y=-346, z=rz),
                "chrome",
            )
            rails.append(side_bar)
    chrome_speedlines = s3d.join(rails[0], *rails[1:])

    neon_trim = s3d.material(
        s3d.at(s3d.box("neon_trim", 2840, 24, 40), y=-588, z=2560),
        *NEON_MAT, emission=1.2,
    )

    return s3d.assembly("wall_marquee_lobby", panel_left, panel_right, lintel,
                        marquee_box, marquee_glow, chrome_speedlines, neon_trim)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/wall_marquee_lobby_3x3.glb")
