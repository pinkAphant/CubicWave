"""Punk rubber duck with pink mohawk, black sunglasses, and studded collar."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 92, 108, 112
YELLOW = ("rubber", "#F5D028")
ORANGE = ("rubber", "#F07822")
PINK = ("plastic", "#E0347A")
BLACK = ("glossy_plastic", "#222428")
STEEL = ("steel", "#C4C9CE")


def build():
    parts = []
    with s3d.facets(16):
        body = s3d.loft("plump_oval_body", s3d.at(s3d.ellipse(70, 76), y=7, z=0), s3d.at(s3d.ellipse(92, 94), y=7, z=58))
        head = s3d.loft("round_head", s3d.at(s3d.circle(38), y=-18, z=42), s3d.at(s3d.circle(56), y=-18, z=96))
    parts += [s3d.material(body, *YELLOW), s3d.material(head, *YELLOW)]
    parts.append(s3d.at(s3d.material(s3d.wedge("upturned_tail", 28, 22, 30, top=8), *YELLOW), y=43, z=38, rz=180))
    parts.append(s3d.at(s3d.material(s3d.box("flat_bill", 36, 24, 10), *ORANGE), y=-42, z=65))
    for side in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box("wing", 10, 42, 24), *YELLOW), x=side * 39, y=9, z=25, ry=side * -18))
        parts.append(s3d.at(s3d.material(s3d.box("black_sunglass_lens", 24, 10, 16), *BLACK), x=side * 15, y=-43, z=74))
    parts.append(s3d.at(s3d.material(s3d.box("sunglass_bridge", 12, 10, 10), *BLACK), y=-43, z=78))
    parts.append(s3d.at(s3d.material(s3d.box("mohawk_root", 12, 48, 12), *PINK), y=-12, z=88))
    with s3d.facets(4):
        for i, y in enumerate((-30, -12, 6)):
            parts.append(s3d.at(s3d.material(s3d.cone("pink_mohawk_spike", 14, 24, d2=2), *PINK), y=y, z=88 if i != 1 else 88))
    parts.append(s3d.at(s3d.material(s3d.box("studded_black_collar", 54, 12, 12), *BLACK), y=-34, z=48))
    for x in (-18, 0, 18):
        parts.append(s3d.at(s3d.material(s3d.box("collar_stud", 10, 10, 10), *STEEL), x=x, y=-43, z=49))
    return s3d.assembly("duck_punk_mohawk", *parts)
