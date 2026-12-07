"""Carved briar wood tobacco pipe with brass band and curved black stem (145x42x58 mm)."""
import sand3d as s3d

BRIAR = ("walnut", "#6E351B")
BRASS = ("brass", "#E0B43E")
STEM = ("glossy_plastic", "#1A1C20")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cone("briar_bowl", 32, 52, 42), *BRIAR), x=-44, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("briar_shank", 18, 42), *BRIAR), x=-26, z=16, ry=82))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_ferrule", 19, 10), *BRASS), x=14, z=22, ry=82))
        parts.append(s3d.at(s3d.material(s3d.cone("vulcanite_stem", 16, 56, 8), *STEM), x=24, z=24, ry=78))
    return s3d.assembly("smoke_hand_pipe_wood_briar", *parts)
