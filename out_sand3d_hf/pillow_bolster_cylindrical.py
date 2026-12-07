"""Pillow: 620 x 190 x 190 mm cylindrical neck-roll bolster pillow, axis along X.

12-facet horizontal cylinder (d=190mm L=600mm, s3d.facets(12), velvet #3E586B)
with flat-settled bottom contact facet, raised end-piping rings (d=194mm, 14mm
wide, velvet #D6B97A), and tufted center button dimples on +/-X end faces.
"""
import sand3d as s3d

VELVET = ("leather", "#3E586B")
PIPE = ("leather", "#D6B97A")

PIECE_META = {"dynamic_root": True, "root_node": "pillow_body"}


def build():
    body = s3d.material(
        s3d.at(s3d.extrude("pillow_body", s3d.polygon(12, 190), 600), ry=90, x=300),
        *VELVET,
    )
    body = s3d.cut(
        body,
        s3d.at(s3d.box("contact_cut", 580, 170, 18), z=0),
        s3d.at(s3d.box("top_cut", 580, 170, 14), z=586),
    )
    rings = s3d.material(
        s3d.at(s3d.extrude("pillow_piping", s3d.polygon(12, 194), 14), ry=90, x=300),
        *PIPE,
    )
    rings = s3d.cut(rings, s3d.at(s3d.box("ring_cut", 580, 170, 16), z=0))
    body = s3d.join(body, rings)
    for sx in (-1, 1):
        body = s3d.hole(body, 16, on=(sx * 280, 0), depth=12)
    return s3d.assembly("pillow_bolster_cylindrical", body)
