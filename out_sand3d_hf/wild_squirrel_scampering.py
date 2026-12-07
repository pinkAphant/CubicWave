"""Outstretched scampering red-brown squirrel caught mid-dash at z=0 (140x380x155mm)."""
import sand3d as s3d

RUSSET = ("leather", "#8A4E28")
BELLY = ("velvet", "#D8C0A0")
EYE = ("glossy_plastic", "#141414")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"front_paw_{sx}", 20, 110), *RUSSET), x=sx * 60, y=75, z=0, rx=-25))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"back_paw_{sx}", 22, 90), *RUSSET), x=sx * 40, y=-55, z=0, rx=10))
            parts.append(s3d.at(s3d.material(s3d.box(f"bead_eye_{sx}", 10, 10, 10), *EYE), x=sx * 20, y=170, z=100))
            parts.append(s3d.at(s3d.material(s3d.cone(f"pointed_ear_{sx}", 16, 22), *RUSSET), x=sx * 16, y=104, z=130))
        body = s3d.at(s3d.material(s3d.cylinder("stretched_body", 120, 170), *RUSSET), y=-60, z=86, rx=-90)
        belly = s3d.at(s3d.material(s3d.box("pale_belly", 70, 18, 50), *BELLY), y=-20, z=32)
        head = s3d.at(s3d.material(s3d.cylinder("thrust_head", 74, 60), *RUSSET), x=-30, y=135, z=102, ry=90)
        snout = s3d.at(s3d.material(s3d.cone("snout", 34, 55, d2=12), *RUSSET), y=155, z=90, rx=-90)
        tail1 = s3d.at(s3d.material(s3d.cone("streaming_tail", 48, 115, d2=18), *RUSSET), y=-55, z=80, rx=90)
    parts += [body, belly, head, snout, tail1]
    return s3d.assembly("wild_squirrel_scampering", *parts)
