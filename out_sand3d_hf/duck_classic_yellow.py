"""Classic low-poly yellow rubber bath duck, seated flat at z=0."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 92, 108, 96
YELLOW = ("rubber", "#F5D028")
ORANGE = ("rubber", "#F07822")
BLACK = ("glossy_plastic", "#202124")


def build():
    parts = []
    with s3d.facets(16):
        body = s3d.loft("plump_oval_body",
                        s3d.at(s3d.ellipse(70, 76), y=7, z=0),
                        s3d.at(s3d.ellipse(92, 94), y=7, z=58))
        head = s3d.loft("round_head",
                        s3d.at(s3d.circle(38), y=-18, z=42),
                        s3d.at(s3d.circle(56), y=-18, z=96))
    parts += [s3d.material(body, *YELLOW), s3d.material(head, *YELLOW)]
    tail = s3d.at(s3d.material(s3d.wedge("upturned_tail_tuft", 28, 22, 30, top=8), *YELLOW), y=43, z=38, rz=180)
    bill = s3d.at(s3d.material(s3d.box("flat_orange_bill", 36, 24, 10), *ORANGE), y=-42, z=65)
    parts += [tail, bill]
    for side in (-1, 1):
        eye = s3d.at(s3d.material(s3d.box("bright_black_eye", 10, 10, 10), *BLACK), x=side * 17, y=-42, z=76)
        parts.append(eye)
    return s3d.assembly("duck_classic_yellow", *parts)
