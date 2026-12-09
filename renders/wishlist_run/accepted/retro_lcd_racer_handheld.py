"""Horizontal 1980s LCD racing handheld game console."""
import sand3d as s3d

SHELL = ("plastic", "#D9D4C8")
FACE = ("plastic", "#3A3632")
SCREEN = ("light", "#A6B88C")
BTN = ("plastic", "#C83828")


def build():
    parts = []
    # Main horizontal shell (112 x 20 x 68)
    shell = s3d.at(s3d.material(s3d.box("handheld_shell", 112, 20, 68), *SHELL), z=0)
    parts.append(shell)

    # Dark faceplate on top (z = 68..72)
    faceplate = s3d.at(s3d.material(s3d.box("handheld_faceplate", 104, 18, 4), *FACE), z=68)
    parts.append(faceplate)

    # Wide LCD screen on left
    screen = s3d.at(s3d.material(s3d.box("lcd_screen", 48, 12, 4), *SCREEN), x=-22, z=72)
    parts.append(screen)

    # Twin directional / turbo buttons on right
    for i, bx in enumerate((22, 40)):
        btn = s3d.at(s3d.material(s3d.box(f"turbo_btn_{i}", 12, 12, 4), *BTN), x=bx, z=72)
        parts.append(btn)

    return s3d.assembly("retro_lcd_racer_handheld", *parts)
