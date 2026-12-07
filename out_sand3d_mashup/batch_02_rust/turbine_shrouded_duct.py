"""Shrouded ducted-fan wind turbine with protective intake ring 1720x1520x3500 mm."""
import sand3d as s3d

TOWER = ("steel", "#42484E")
DUCT = ("painted_metal", "#4C606C")
BLADE = ("painted_metal", "#D6A832")
HUB = ("steel", "#32363B")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_pad", 960, 960, 120), *TOWER), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("pole_mast", 340, 2330, d2=190), *TOWER), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("nacelle", 340, 740, 320), *HUB), z=2450))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cone("nose_cone", 280, 260, d2=40), *HUB), y=-370, z=2610, rx=90))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.tube("shroud_ring", 1680, 1520, 460), *DUCT), y=-180, z=2610, rx=90))
    for bi in range(3):
        ang = bi * (360 // 3)
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{bi}", 140, 34, 740), *BLADE), y=-420, z=2610, ry=ang))
    return s3d.assembly("turbine_shrouded_duct", *parts)
