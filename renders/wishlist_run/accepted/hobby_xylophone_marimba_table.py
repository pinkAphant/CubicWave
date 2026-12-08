"""Tabletop wooden xylophone with two mallets: walnut trapezoid frame, 15 graduated oak tone bars, birch mallets with rubber tips."""
import sand3d as s3d

W, D, H = 580, 280, 110
WALNUT = ("walnut", "#4e301b")
OAK = ("oak", "#b8733a")
BIRCH = ("birch", "#e8d2b0")
RUBBER = ("rubber", "#d42626")

N = 15


def build():
    parts = []
    # trapezoid walnut frame: full-depth front rail + tapered side rails
    parts.append(s3d.material(s3d.at(s3d.box("frame_front_rail", W, 40, 24), y=-120, z=0), *WALNUT))
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"frame_side_rail_{sx}", 24, 240, 24), x=sx * 278, z=0), *WALNUT))
    # 15 graduated oak tone bars, long bass bars at the back
    for i in range(N):
        t = i / (N - 1)
        length = 240 - 150 * t
        yc = -100 + 200 * t
        z = 24 + 10 * t
        parts.append(s3d.material(s3d.at(s3d.box(f"tone_bar_{i}", 26, length, 12), y=yc, z=z), *OAK))
    # two birch mallets lying across the front rail
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"mallet_shaft_{sx}", 12, 200, 12), x=sx * 120, y=-20, z=24), *BIRCH))
        parts.append(s3d.material(s3d.at(s3d.box(f"mallet_head_{sx}", 30, 30, 30), x=sx * 120, y=95, z=20), *RUBBER))
    return s3d.assembly("hobby_xylophone_marimba_table", *parts)
