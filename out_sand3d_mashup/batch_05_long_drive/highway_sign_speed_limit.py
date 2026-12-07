"""Bullet-riddled white rectangular desert speed-limit highway sign on rusted U-post (620x120x2260 mm)."""
import sand3d as s3d

WHT = ("painted_metal", "#CFC9BC")
BLK = ("painted_metal", "#24262A")
RUST = ("steel", "#6E4228")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("post", 64, 42, 2180), *RUST))
    plate = s3d.at(s3d.material(s3d.box("speed_plate", 610, 16, 760), *WHT), y=-30, z=1480)
    with s3d.facets(10):
        h1 = s3d.at(s3d.cylinder("hole_1", 34, 60), x=-120, y=0, z=1890, rx=90)
        h2 = s3d.at(s3d.cylinder("hole_2", 28, 60), x=145, y=0, z=1720, rx=90)
        h3 = s3d.at(s3d.cylinder("hole_3", 32, 60), x=60, y=0, z=1640, rx=90)
    parts.append(s3d.cut(plate, h1, h2, h3))
    parts.append(s3d.at(s3d.material(s3d.box("num_bar", 320, 10, 210), *BLK), y=-40, z=1610))
    parts.append(s3d.at(s3d.material(s3d.box("hdr_bar", 420, 10, 80), *BLK), y=-40, z=2060))
    asm = s3d.assembly("highway_sign_speed_limit", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
