"""Cylindrical walnut cedar-spill holder cup seated at z=0 filled with fanned pine lighting strips."""
import sand3d as s3d

WALNUT = ("walnut", "#6C4A30")
PINE = ("pine", "#C89E68")


def build():
    with s3d.facets(12):
        cup_outer = s3d.at(s3d.cylinder("spill_cup_outer", 76, 110), z=0)
        cup_cav = s3d.at(s3d.cylinder("spill_cup_cav", 60, 96), z=14)
        cup = s3d.at(s3d.material(s3d.cut(cup_outer, cup_cav), *WALNUT), z=0)

    parts = [cup]
    for i, (sx, sy, rx, ry) in enumerate(((-10, -6, -14, 8), (0, 4, 6, -12), (10, -4, -8, 14))):
        strip = s3d.at(s3d.material(s3d.box(f"cedar_strip_{i}", 10, 10, 150), *PINE), x=sx, y=sy, z=14, rx=rx, ry=ry)
        parts.append(strip)

    return s3d.assembly("cigar_cedar_spill_jar", *parts)
