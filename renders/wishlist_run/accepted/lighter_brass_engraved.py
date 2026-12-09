"""Brushed brass windproof flip-top lighter seated at z=0 with closed bevelled lid, side hinge barrel, and bottom stamp."""
import sand3d as s3d

BRASS = ("brass", "#c9a24b")
STEEL = ("brushed_steel", "#b8bec4")


def build():
    parts = []
    body = s3d.chamfer(s3d.box("lighter_body", 38, 14, 42), 2)
    parts.append(s3d.material(s3d.at(body, z=0), *BRASS))
    lid = s3d.chamfer(s3d.box("flip_top_lid", 38, 14, 12), 2)
    parts.append(s3d.material(s3d.at(lid, z=42), *BRASS))
    with s3d.facets(8):
        hinge = s3d.cylinder("side_hinge_barrel", 8, 22)
        parts.append(s3d.material(s3d.at(hinge, x=-8, y=7, z=38, ry=90), *STEEL))
        stamp = s3d.cylinder("bottom_stamp", 18, 2)
        parts.append(s3d.material(s3d.at(stamp, z=-2), *BRASS))
    return s3d.assembly("lighter_brass_engraved", *parts)
