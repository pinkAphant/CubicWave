"""Curved-runner red and gold wooden Santa sleigh with velvet seat (480x240x250 mm)."""
import sand3d as s3d

RED = ("painted_metal", "#B81D24")
GOLD = ("brass", "#DFB13B")
VELVET = ("velvet", "#7A161C")


def build():
    parts = []
    for sgn, nm in ((-1, "l"), (1, "r")):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{nm}", 460, 16, 16), *GOLD), y=sgn * 95, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_curl_{nm}", 56, 16, 16), *GOLD), x=-242, y=sgn * 95, z=18, ry=-38))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{nm}", 16, 16, 64), *GOLD), x=-140, y=sgn * 95, z=16))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{nm}", 16, 16, 64), *GOLD), x=140, y=sgn * 95, z=16))
        parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box(f"side_wall_{nm}", 340, 18, 120), *RED), 4), y=sgn * 98, z=78))
    parts.append(s3d.at(s3d.material(s3d.box("sleigh_floor", 340, 196, 18), *RED), z=76))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("sleigh_seat", 120, 180, 44), *VELVET), 8), x=40, z=94))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("sleigh_back", 24, 196, 150), *RED), 5), x=164, z=94, ry=15))
    parts.append(s3d.at(s3d.material(s3d.box("sleigh_front_dash", 24, 196, 110), *RED), x=-162, z=94, ry=-20))
    return s3d.assembly("xmas_sleigh_santa_wooden", *parts)
