import sand3d as s3d

WIDTH = 260
DEPTH = 120
HEIGHT = 210
WHITE = ("ceramic", "#faf7f2")
GOLD = ("brass", "#d4a843")


def rabbit(parts, tag, x, body_h, body_w, head_z, ear_h, crouch=False):
    with s3d.facets(8):
        lower = s3d.at(s3d.ellipse(body_w, 100 if crouch else 76), z=10)
        upper = s3d.at(s3d.ellipse(body_w - 12, 88 if crouch else 64), z=body_h + 10)
        body = s3d.loft(f"{tag}_sculpted_body", lower, upper)
        parts.append(s3d.at(s3d.material(body, *WHITE), x=x))
        h0 = s3d.at(s3d.ellipse(54, 54), z=head_z + 10)
        h1 = s3d.at(s3d.ellipse(46, 46), z=head_z + 58)
        head = s3d.loft(f"{tag}_rabbit_head", h0, h1)
        parts.append(s3d.at(s3d.material(head, *WHITE), x=x, y=-12))
    for side in (-1, 1):
        ear = s3d.box(f"{tag}_ear_{side}", 20, 18, ear_h)
        parts.append(s3d.at(s3d.material(ear, *WHITE), x=x + side * 15, y=-8, z=head_z + 52, ry=side * 10))
        inset = s3d.box(f"{tag}_gold_inner_ear_{side}", 10, 10, ear_h - 20)
        parts.append(s3d.at(s3d.material(inset, *GOLD), x=x + side * 15, y=-20, z=head_z + 62, ry=side * 10))


def build():
    parts = [s3d.material(s3d.box("trio_ceramic_display_base", 260, 120, 10), *WHITE)]
    rabbit(parts, "standing", -87, 98, 64, 92, 65)
    rabbit(parts, "sitting", 0, 60, 80, 54, 58)
    rabbit(parts, "crouching", 87, 38, 72, 32, 38, crouch=True)
    return s3d.assembly("easter_ceramic_bunny_trio", *parts)
