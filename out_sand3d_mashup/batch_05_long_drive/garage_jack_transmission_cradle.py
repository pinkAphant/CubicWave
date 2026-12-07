"""Heavy shop hydraulic transmission jack on 4-caster H-frame with adjustable tilt cradle (660x660x1280 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#A82A24")
CHROME = ("chrome", "#CFD6DC")
WHEEL = ("rubber", "#222426")


def build():
    parts = []
    with s3d.facets(14):
        for sx in (-290, 290):
            for sy in (-290, 290):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"cast_{sx}_{sy}", 76, 36), *WHEEL), x=sx, y=sy, z=38, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("leg_x", 640, 62, 52), *RED), z=76))
    parts.append(s3d.at(s3d.material(s3d.box("leg_y", 62, 640, 52), *RED), z=76))
    with s3d.facets(18):
        parts.append(s3d.at(s3d.material(s3d.cylinder("outer_col", 105, 640), *RED), z=125))
        parts.append(s3d.at(s3d.material(s3d.cylinder("inner_ram", 64, 420), *CHROME), z=765))
    # Top transmission cradle plate + 4 corner fingers
    parts.append(s3d.at(s3d.material(s3d.box("cradle_plate", 320, 320, 26), *RED), z=1185))
    for sx in (-145, 145):
        for sy in (-145, 145):
            parts.append(s3d.at(s3d.material(s3d.box(f"finger_{sx}_{sy}", 28, 28, 72), *CHROME), x=sx, y=sy, z=1210))
    asm = s3d.assembly("garage_jack_transmission_cradle", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
