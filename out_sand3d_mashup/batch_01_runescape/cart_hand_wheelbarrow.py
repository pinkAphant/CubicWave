"""Lumbridge farmer oak hand wheelbarrow with soil load (1480x680x740mm)."""
import sand3d as s3d

WOOD_MAT = ('oak', '#7C5532')
IRON_MAT = ('steel', '#3A3E45')
CARGO_MAT = ('soil', '#5E4530')


def build():
    parts = []
    with s3d.facets(18):
        wheel = s3d.at(s3d.torus("front_wheel", 380, 44), x=540, z=212, rx=90)
        hub = s3d.at(s3d.cylinder("wheel_hub", 90, 96), x=540, y=-48, z=212, rx=90)
        parts.extend([s3d.material(wheel, *IRON_MAT), s3d.material(hub, *WOOD_MAT)])
    for i, sy in enumerate((-1, 1)):
        handle = s3d.at(s3d.box("handle_beam_%d" % i, 1340, 48, 48), x=-80, y=sy * 230, z=320, ry=-6)
        leg = s3d.at(s3d.box("rear_leg_%d" % i, 48, 48, 340), x=-360, y=sy * 220, z=0)
        parts.extend([s3d.material(handle, *WOOD_MAT), s3d.material(leg, *WOOD_MAT)])
    tray_raw = s3d.at(s3d.box("barrow_tray", 840, 560, 320), x=40, z=340)
    tray_cut = s3d.at(s3d.box("barrow_cut", 760, 480, 280), x=40, z=390)
    load = s3d.at(s3d.dome("soil_load", 520, 180), x=40, z=540)
    parts.extend([s3d.material(s3d.cut(tray_raw, tray_cut), *WOOD_MAT), s3d.material(load, *CARGO_MAT)])
    return s3d.assembly("cart_hand_wheelbarrow", *parts)
