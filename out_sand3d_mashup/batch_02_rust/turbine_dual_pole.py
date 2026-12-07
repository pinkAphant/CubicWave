"""Dual-blade monopole tubular steel wind generator with junction box 2600x1400x4400 mm."""
import sand3d as s3d

POLE = ("painted_metal", "#5E6870")
HUB = ("steel", "#383D43")
BLADE = ("painted_metal", "#D6D8DA")
BOX = ("painted_metal", "#3D5C48")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_pad", 960, 960, 120), *POLE), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("pole_mast", 340, 3230, d2=190), *POLE), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("junction_box", 280, 180, 380), *BOX), x=240, z=980))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *HUB), z=3350))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *HUB), y=-370, z=3510, rx=90))
    for bi in range(2):
        ang = bi * (360 // 2)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 1080), *BLADE), y=-420, z=3510, ry=ang))
    return s3d.assembly("turbine_dual_pole", *parts)
