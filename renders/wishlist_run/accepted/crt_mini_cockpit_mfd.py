"""Miniature 5-inch cockpit MFD CRT unit with 16 bezel buttons."""
import sand3d as s3d

WIDTH = 210
DEPTH = 260
HEIGHT = 220

BOX_MAT = ('painted_metal', '#26282c')
BTN_MAT = ('plastic', '#181a1e')
SCREEN_MAT = ('light', '#44dd66')


def build():
    parts = []
    # Matte-black avionics box (210 x 260 x 220)
    box = s3d.at(s3d.material(s3d.box('mfd_avionics_box', WIDTH, DEPTH, HEIGHT), *BOX_MAT), z=0)
    parts.append(box)

    # Glowing square phosphor screen on front (-Y)
    screen = s3d.at(
        s3d.material(s3d.box('mfd_phosphor_screen', 120, 12, 120), *SCREEN_MAT),
        x=0,
        y=-DEPTH // 2 + 4,
        z=50,
    )
    parts.append(screen)

    # 16 bezel buttons around the screen (8 on top, 8 on bottom)
    with s3d.facets(6):
        for i in range(8):
            bx = -70 + i * 20
            btn_top = s3d.at(
                s3d.material(s3d.cylinder(f'mfd_bezel_btn_top_{i}', 10, 10), *BTN_MAT),
                x=bx,
                y=-DEPTH // 2 - 2,
                z=186,
                rx=90,
            )
            btn_bot = s3d.at(
                s3d.material(s3d.cylinder(f'mfd_bezel_btn_bot_{i}', 10, 10), *BTN_MAT),
                x=bx,
                y=-DEPTH // 2 - 2,
                z=24,
                rx=90,
            )
            parts.extend([btn_top, btn_bot])

    return s3d.assembly('crt_mini_cockpit_mfd', *parts)
