"""Kourend dark-altar obelisk with twin side crystal pylons (980x820x2300mm)."""
import sand3d as s3d

STONE_MAT = ('rock', '#3A3747')
GLOW_MAT = ('light', '#7C66FF')
TRIM_MAT = ('rock', '#4E4A60')


def build():
    parts = []
    p1 = s3d.chamfer(s3d.box("obelisk_plinth_1", 980, 820, 160), 16)
    p2 = s3d.at(s3d.chamfer(s3d.box("obelisk_plinth_2", 744, 623, 140), 14), z=160)
    parts.extend([s3d.material(p1, *STONE_MAT), s3d.material(p2, *TRIM_MAT)])
    with s3d.facets(4):
        shaft = s3d.at(s3d.cone("main_shaft", 480, 1680, 280), z=300, rz=45)
        cap = s3d.at(s3d.cone("main_cap", 280, 320, 0), z=1980, rz=45)
        parts.extend([s3d.material(shaft, *STONE_MAT), s3d.material(cap, *GLOW_MAT)])
        for i, sx in enumerate((-1, 1)):
            pylon = s3d.at(s3d.cone("side_pylon_%d" % i, 210, 960, 80), x=sx * 360, z=160, rz=45)
            parts.append(s3d.material(pylon, *TRIM_MAT))
    return s3d.assembly("obelisk_kourend_dark", *parts)
