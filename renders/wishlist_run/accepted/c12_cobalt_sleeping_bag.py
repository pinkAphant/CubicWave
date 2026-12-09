"""Rust C12 cobalt skin sleeping bag seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) rolled-edge tactical sleeping bag with quilted baffle seams and pillow. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COBALT = ("fabric", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
DARK = ("fabric", "#182438")
PILLOW = ("fabric", "#C8CDD2")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("bag_body", 260, 1800), y=900, z=130, rx=90), *COBALT))
        parts.append(s3d.material(s3d.at(s3d.cylinder("rolled_foot", 280, 120), y=900, z=140, rx=90), *DARK))
        parts.append(s3d.material(s3d.at(s3d.cylinder("rolled_head", 280, 120), y=-900, z=140, rx=90), *DARK))
        parts.append(s3d.material(s3d.at(s3d.sphere("pillow", 220), y=-760, z=180), *PILLOW))
    for i, y in enumerate((-540, -180, 180, 540)):
        parts.append(s3d.material(s3d.at(s3d.box(f"baffle_{i}", 270, 24, 24), y=y, z=248), *STEEL))
    return s3d.assembly("c12_cobalt_sleeping_bag", *parts)
