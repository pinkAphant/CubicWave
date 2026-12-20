"""Weathered concrete Jersey roadblock barrier with bolted steel fence topper."""
import sand3d as s3d

CONCRETE = ("concrete", "#969288")
STEEL = ("steel", "#5C4030")


def build():
    parts = []
    # Tapered concrete highway Jersey barrier (2100 x 620 x 680)
    bot = s3d.at(s3d.rect(2100, 620), z=0)
    mid = s3d.at(s3d.rect(2100, 260), z=340)
    top = s3d.at(s3d.rect(2100, 140), z=680)
    parts.append(s3d.material(s3d.loft("jersey_concrete", bot, mid, top), *CONCRETE))

    # Steel pipe-and-mesh anti-climb extension (z=680..920)
    with s3d.facets(8):
        for sx in (-980, 980):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"post_{sx}", 44, 240), *STEEL), x=sx, z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_rail", 40, 2020), *STEEL), x=-1010, z=900, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("mid_rail", 24, 2020), *STEEL), x=-1010, z=790, ry=90))
    for mx in range(-840, 841, 240):
        parts.append(s3d.at(s3d.material(s3d.box(f"mesh_{mx}", 16, 16, 200), *STEEL), x=mx, z=700))

    return s3d.assembly("security_jersey_barrier_gate", *parts)
