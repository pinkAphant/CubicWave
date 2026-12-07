"""Port Sarim heavy timber wharf signal beacon tripod (740x740x1980mm)."""
import sand3d as s3d

SHAFT_MAT = ('oak', '#744F2C')
BASE_MAT = ('steel', '#383C42')
FLAME_MAT = ('light', '#FF6618')


def build():
    parts = []
    with s3d.facets(16):
        for i, ang in enumerate((0, 120, 240)):
            leg = s3d.at(s3d.cylinder("beacon_leg_%d" % i, 64, 1610), x=0, y=320, z=10, rx=-11, rz=ang)
            pad = s3d.at(s3d.cylinder("beacon_pad_%d" % i, 96, 20), x=0, y=320, z=0, rz=ang)
            parts.extend([s3d.material(leg, *SHAFT_MAT), s3d.material(pad, *BASE_MAT)])
        basket = s3d.at(s3d.cone("beacon_basket", 280, 260, 440), z=1460)
        flame = s3d.at(s3d.cone("beacon_flame", 260, 340, 0), z=1680)
        parts.extend([s3d.material(basket, *BASE_MAT), s3d.material(flame, *FLAME_MAT)])
    return s3d.assembly("torch_wharf_beacon", *parts)
