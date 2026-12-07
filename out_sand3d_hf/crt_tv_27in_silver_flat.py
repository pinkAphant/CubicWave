"""crt_tv_27in_silver_flat — 720x560x590 mm heavy 27-inch silver-bezel flat-face
CRT, side speaker columns, tapered rear shell with carry handholds, base z=0."""
import sand3d as s3d

BEZEL = ("plastic", "#B8BFC6")
SHELL = ("plastic", "#3E434A")
GLASS = ("glass", "#1B2229")
RUBBER = ("rubber", "#181A1C")


def build():
    parts = []
    for sx in (-1, 1):
        for fx in (280, 170):
            foot = s3d.at(s3d.box(f"rubber_foot_{sx}_{fx}", 90, 90, 24),
                          x=sx * fx, y=-180, z=0)
            parts.append(s3d.material(foot, *RUBBER))

    bezel = s3d.box("silver_front_bezel", 720, 120, 570)
    for i, sx in enumerate((-1, 1)):
        bezel = s3d.cut(bezel, s3d.at(
            s3d.box(f"grille_channel_{i}", 34, 30, 430), x=sx * 310,
            y=-260, z=90))
    bezel = s3d.at(bezel, y=-200, z=20)
    parts.append(s3d.material(bezel, *BEZEL))

    for i, sx in enumerate((-1, 1)):
        speaker = s3d.at(s3d.box(f"speaker_column_{i}", 60, 30, 430),
                         x=sx * 305, y=-275, z=90)
        parts.append(s3d.material(speaker, *SHELL))

    screen = s3d.at(s3d.box("flat_glass_tube", 560, 16, 420), y=-268, z=95)
    parts.append(s3d.material(screen, *GLASS))

    rear = s3d.at(s3d.box("tapered_rear_shell", 560, 400, 480), y=60, z=65)
    for i, sx in enumerate((-1, 1)):
        rear = s3d.cut(rear, s3d.at(
            s3d.box(f"carry_handhold_{i}", 120, 30, 40), x=sx * 180,
            y=255, z=470))
    parts.append(s3d.material(rear, *SHELL))

    alcove = s3d.at(s3d.box("rear_input_alcove", 200, 10, 120), y=265,
                    z=200)
    parts.append(s3d.material(alcove, *SHELL))
    return s3d.assembly("crt_tv_27in_silver_flat", *parts)
