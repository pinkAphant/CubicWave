"""Falador Palace three-branch gilded standing candelabra (640x640x1780mm)."""
import sand3d as s3d

SHAFT_MAT = ('brass', '#DFB84C')
BASE_MAT = ('marble', '#DCE0E6')
FLAME_MAT = ('light', '#FFE169')


def build():
    parts = []
    with s3d.facets(16):
        foot = s3d.cone("cand_foot", 460, 110, 180)
        stem = s3d.at(s3d.cylinder("cand_stem", 68, 1320), z=110)
        arm_bar = s3d.at(s3d.box("cand_crossbar", 560, 44, 44), z=1380)
        parts.extend([s3d.material(foot, *BASE_MAT), s3d.material(stem, *SHAFT_MAT), s3d.material(arm_bar, *SHAFT_MAT)])
        for i, cx in enumerate((-260, 0, 260)):
            dish = s3d.at(s3d.cylinder("candle_dish_%d" % i, 96, 26), x=cx, z=1424)
            wax = s3d.at(s3d.cylinder("candle_wax_%d" % i, 44, 210), x=cx, z=1450)
            fl = s3d.at(s3d.cone("candle_flame_%d" % i, 32, 86, 0), x=cx, z=1660)
            parts.extend([s3d.material(dish, *SHAFT_MAT), s3d.material(wax, *BASE_MAT), s3d.material(fl, *FLAME_MAT)])
    return s3d.assembly("torch_castle_candelabra", *parts)
