"""Barbarian Village timber fire-basket pole with iron hoops (520x520x1820mm)."""
import sand3d as s3d

SHAFT_MAT = ('oak', '#6B4A2B')
BASE_MAT = ('steel', '#32353B')
FLAME_MAT = ('light', '#FF5C1A')


def build():
    parts = []
    with s3d.facets(16):
        b1 = s3d.chamfer(s3d.box("torch_base", 420, 420, 110), 14)
        b2 = s3d.at(s3d.cone("torch_collar", 260, 90, 110), z=110)
        shaft = s3d.at(s3d.cylinder("torch_shaft", 74, 1260), z=200)
        cup = s3d.at(s3d.cone("torch_cup", 110, 180, 240), z=1460)
        flame = s3d.at(s3d.cone("torch_flame", 170, 240, 0), z=1610)
        parts.extend([s3d.material(b1, *BASE_MAT), s3d.material(b2, *SHAFT_MAT), s3d.material(shaft, *SHAFT_MAT), s3d.material(cup, *SHAFT_MAT), s3d.material(flame, *FLAME_MAT)])
        for i in range(4):
            bar = s3d.at(s3d.box("cage_bar_%d" % i, 20, 20, 190), x=0, y=110, z=1480, rz=i * 90)
            parts.append(s3d.material(bar, *BASE_MAT))
    return s3d.assembly("torch_barbarian_pole", *parts)
