"""Weathered concrete Jersey roadblock barrier with bolted steel fence topper."""
import sand3d as s3d

CONCRETE = ("concrete", "#969288")
STEEL = ("steel", "#5C4030")


def build():
    # Tapered concrete Jersey barrier (2100 x 620 x 680)
    bot_prof = s3d.at(s3d.rect(620, 2100), z=0)
    top_prof = s3d.at(s3d.rect(240, 2100), z=680)
    jersey = s3d.material(s3d.loft("jersey_barrier", bot_prof, top_prof), *CONCRETE)

    # Steel pipe-and-mesh anti-climb extension (z=680..920)
    parts = [jersey]
    with s3d.facets(8):
        for sx in (-1, 1):
            post = s3d.at(s3d.cylinder(f"top_post_{sx}", 36, 240), x=sx * 980, z=680)
            parts.append(s3d.material(post, *STEEL))
        rail = s3d.at(s3d.cylinder("top_rail", 36, 2000), x=-1000, z=900, ry=90)
        parts.append(s3d.material(rail, *STEEL))

    # Horizontal mesh wires
    for wz in (740, 820):
        wire = s3d.at(s3d.box(f"mesh_wire_{wz}", 1960, 12, 12), z=wz)
        parts.append(s3d.material(wire, *STEEL))

    return s3d.assembly("security_jersey_barrier_gate", *parts)
