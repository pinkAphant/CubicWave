"""Compact roof-mounted tri-blade wind generator on concrete ballast base 1640x1240x2400 mm."""
import sand3d as s3d

BASE = ("concrete", "#7A7C7E")
POLE = ("steel", "#454A50")
BLADE = ("painted_metal", "#D0D4D8")
TAIL = ("painted_metal", "#D49B2A")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_pad", 960, 960, 120), *BASE), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("pole_mast", 340, 1230, d2=190), *POLE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *POLE), z=1350))
    parts.append(s3d.at(s3d.material(s3d.box("tail_boom", 54, 620, 54), *POLE), y=620, z=1480))
    parts.append(s3d.at(s3d.material(s3d.box("tail_fin", 30, 420, 480), *TAIL), y=940, z=1390))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *POLE), y=-370, z=1510, rx=90))
    for bi in range(3):
        ang = bi * (360 // 3)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 740), *BLADE), y=-420, z=1510, ry=ang))
    return s3d.assembly("turbine_rooftop_compact", *parts)
