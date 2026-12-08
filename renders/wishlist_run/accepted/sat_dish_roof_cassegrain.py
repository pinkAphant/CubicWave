"""Roof-mount Cassegrain microwave dish with tripod sled and sub-reflector."""
import sand3d as s3d

STEEL = ("steel", "#484C52")
DISH = ("painted_metal", "#D4CFC4")
DARK = ("painted_metal", "#2A2E34")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-420, -420), (420, -420), (0, 420))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tripod_leg_{i}", 48, 420), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("sled_plate", 960, 960, 40), *STEEL), z=420))
    parts.append(s3d.at(s3d.material(s3d.box("az_pedestal", 220, 220, 260), *STEEL), z=460))
    parts.append(s3d.at(s3d.material(s3d.box("yoke_bar", 760, 120, 80), *STEEL), z=720))
    for i, sx in enumerate((-340, 340)):
        parts.append(s3d.at(s3d.material(s3d.box(f"yoke_arm_{i}", 60, 120, 420), *STEEL), x=sx, z=720))

    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cone("main_dish", 1300, 220, d2=220), *DISH), y=110, z=1080, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cone("sub_reflector", 220, 260, d2=40), *DARK), y=-220, z=1080, rx=-90))
    parts.append(s3d.at(s3d.material(s3d.box("feed_boom", 40, 420, 40), *STEEL), y=-210, z=1060))
    parts.append(s3d.at(s3d.material(s3d.box("rx_lna", 120, 160, 120), *DARK), y=-420, z=1020))
    return s3d.assembly("sat_dish_roof_cassegrain", *parts)
