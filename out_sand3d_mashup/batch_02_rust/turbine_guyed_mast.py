"""Guyed-wire tall mast wind turbine with anchored footplates 2400x2400x4600 mm."""
import sand3d as s3d

MAST = ("steel", "#484E54")
WIRE = ("chrome", "#9EA6AE")
BLADE = ("painted_metal", "#C8C4B6")
HUB = ("painted_metal", "#7C3D28")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_pad", 960, 960, 120), *MAST), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("pole_mast", 340, 3430, d2=190), *MAST), z=120))
    for gx, gy in ((-1050, 0), (1050, 0), (0, -1050), (0, 1050)):
        parts.append(s3d.at(s3d.material(s3d.box(f"anchor_{gx}_{gy}", 160, 160, 80), *MAST), x=gx, y=gy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *HUB), z=3550))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *HUB), y=-370, z=3710, rx=90))
    for bi in range(3):
        ang = bi * (360 // 3)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 1080), *BLADE), y=-420, z=3710, ry=ang))
    return s3d.assembly("turbine_guyed_mast", *parts)
