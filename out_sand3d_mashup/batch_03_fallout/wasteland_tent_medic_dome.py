"""Domed canvas Red-Cross wasteland field-medic tent (2800x2800x2140mm)."""
import sand3d as s3d

TARP = ("fabric", "#C8C2B0")
FRAME = ("painted_metal", "#A83228")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_ring", 2800, 80), *WOOD), z=0))
        parts.append(s3d.at(s3d.material(s3d.dome("canvas_dome", 2800, 2060), *TARP), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("entry_vestibule", 920, 680, 1480), *FRAME), y=-1520, z=0))
    return s3d.assembly("wasteland_tent_medic_dome", *parts)
