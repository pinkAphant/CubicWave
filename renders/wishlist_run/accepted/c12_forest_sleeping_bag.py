"""Rust C12 forest skin sleeping bag seated at z=0: olive drab (#4b5d36) and dark oak (#5c3a21) rolled-edge tactical sleeping bag with quilted baffle seams and pillow. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OLIVE = ("fabric", "#4B5D36")
OAK = ("fabric", "#5C3A21")
STEEL = ("brushed_steel", "#AEB5BC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("bag_body", 260, 1800), *OLIVE), y=900, z=130, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("rolled_foot_edge", 260, 40), *OAK), y=-880, z=130, rx=90))
        parts.append(s3d.at(s3d.material(s3d.torus("rolled_head_edge", 260, 40), *OAK), y=880, z=130, rx=90))
        parts.append(s3d.at(s3d.material(s3d.sphere("pillow", 220), *OAK), y=680, z=220))
    for i, y in enumerate((-500, -100, 300)):
        parts.append(s3d.at(s3d.material(s3d.box(f"baffle_seam_{i}", 270, 20, 20), *OAK), y=y, z=250))
    parts.append(s3d.at(s3d.material(s3d.box("zipper_pull", 20, 60, 20), *STEEL), x=130, y=-700, z=130))
    return s3d.assembly("c12_forest_sleeping_bag", *parts)
