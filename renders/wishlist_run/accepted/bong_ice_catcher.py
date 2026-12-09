"""Tall ice-catcher water pipe with three pinched neck dimples."""
import sand3d as s3d

GLASS = ("glass", "#d4eef4")
SNOW = ("snow", "#eef8fc")
CERAMIC = ("ceramic", "#d86a38")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("ice_catcher_foot", 138, 14), *GLASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("ice_catcher_bulb", 138, 180, d2=96), *GLASS), z=14))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ice_catcher_neck", 96, 186), *GLASS), z=194))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ice_catcher_collar", 108, 16), *GLASS), z=364))
        parts.append(s3d.at(s3d.material(s3d.cone("ceramic_bowl", 24, 34, d2=44), *CERAMIC), x=62, z=346))
    for i, dz in enumerate((220, 265, 310)):
        parts.append(s3d.at(s3d.material(s3d.box(f"pinch_dimple_{i}", 12, 12, 24), *GLASS), x=48, z=dz))
        parts.append(s3d.at(s3d.material(s3d.box(f"pinch_dimple_b_{i}", 12, 12, 24), *GLASS), x=-48, z=dz))
    for i, (x, y, z) in enumerate(((-20, 0, 24), (20, 0, 24), (0, 20, 24), (0, -20, 24), (0, 0, 60))):
        parts.append(s3d.at(s3d.material(s3d.box(f"snow_ice_cube_{i}", 24, 24, 24), *SNOW), x=x, y=y, z=z))
    return s3d.assembly("bong_ice_catcher", *parts)
