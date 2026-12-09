"""Festive parade ribbon baton wand on stand seated at z=0."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
BRASS = ("brass", "#D6A84A")
RIBBON = ("fabric", "#E63946")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("wand_stand", 140, 24), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wand_staff", 24, 720), *OAK), z=24))
        parts.append(s3d.at(s3d.material(s3d.sphere("wand_star", 110), *BRASS), z=744))
    for i in range(4):
        parts.append(s3d.at(s3d.material(s3d.box(f"ribbon_{i}", 14, 14, 260), *RIBBON), x=42, z=620 - i * 20, rz=i * 90))
    return s3d.assembly("wf_euro_carnival_ribbon_wand", *parts)
