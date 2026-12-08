"""Cardboard-crate cat coin bank with red fish button and peeking paw."""
import sand3d as s3d

CRATE = ("painted_metal", "#D8B478")
RED = ("plastic", "#D94238")
PAW = ("ceramic", "#F2F4F6")
DARK = ("painted_metal", "#2B2D30")


def build():
    parts = []
    # Hollowed cardboard-crate coin bank (120 x 84 x 84 at y=+9)
    crate_outer = s3d.at(s3d.box("crate_outer", 120, 84, 84), y=9, z=0)
    crate_cav = s3d.at(s3d.box("crate_cav", 104, 68, 72), y=9, z=12)
    parts.append(s3d.material(s3d.cut(crate_outer, crate_cav), *CRATE))

    # Red fish button plate on front (-Y)
    fish_body = s3d.at(s3d.box("fish_button", 48, 10, 22), y=-37, z=32)
    fish_tail = s3d.at(s3d.wedge("fish_tail", 18, 10, 22), x=30, y=-37, z=32)
    parts.extend([s3d.material(fish_body, *RED), s3d.material(fish_tail, *RED)])

    # Peekin white ceramic kitten paw over front rim
    paw = s3d.at(s3d.box("kitten_paw", 26, 22, 20), x=-32, y=-28, z=78)
    parts.append(s3d.material(paw, *PAW))

    # Two tiny dark eyes on front face
    for sx in (-18, 18):
        eye = s3d.at(s3d.box(f"cat_eye_{sx}", 10, 10, 10), x=sx, y=-37, z=62)
        parts.append(s3d.material(eye, *DARK))

    return s3d.assembly("bank_cat_stealing_box", *parts)
