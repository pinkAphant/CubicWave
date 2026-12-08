import sand3d as s3d

WIDTH = 240
DEPTH = 140
HEIGHT = 260
MINT = ("painted_metal", "#a7f3d0")
YELLOW = ("plastic", "#fde047")
GREEN = ("plastic", "#15803d")


def build():
    parts = []
    profile = s3d.poly([(0, 0), (60, 0), (70, 140), (58, 140), (48, 12), (0, 12)])
    with s3d.facets(8):
        can = s3d.revolve("open_flared_watering_can", profile)
        parts.append(s3d.at(s3d.material(can, *MINT), x=25))
        spout = s3d.cone("flared_pouring_spout_rose", 34, 96, d2=38)
        parts.append(s3d.at(s3d.material(spout, *MINT), x=-24, z=58, ry=-90))
        handle = s3d.wire("curved_loop_handle", [(82, 0, 120), (113, 0, 132), (113, 0, 72), (80, 0, 45)], 14)
        parts.append(s3d.material(handle, *MINT))
        for i, (x, y, top) in enumerate(((-5, -20, 210), (25, 15, 230), (52, -12, 200), (10, 35, 195))):
            stem = s3d.box(f"daffodil_stem_{i}", 12, 12, top - 12)
            parts.append(s3d.at(s3d.material(stem, *GREEN), x=x, y=y, z=12))
            trumpet = s3d.cone(f"daffodil_trumpet_{i}", 20, 30, d2=48)
            parts.append(s3d.at(s3d.material(trumpet, *YELLOW), x=x, y=y, z=top))
    return s3d.assembly("easter_watering_can_floral", *parts)
