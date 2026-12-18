"""Coiled 15m slackline webbing with steel ratchet tensioner and tree protectors."""
import sand3d as s3d

ORANGE = ("fabric", "#FF7B24")
STEEL = ("steel", "#D0D6DC")
GREEN = ("fabric", "#1F5E3B")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("webbing_coil", 180, 22), *ORANGE), z=0))
        parts.append(s3d.at(s3d.material(s3d.torus("webbing_coil_2", 180, 22), *ORANGE), z=22))
        parts.append(s3d.at(s3d.material(s3d.torus("webbing_coil_3", 180, 22), *ORANGE), z=44))
        parts.append(s3d.at(s3d.material(s3d.tube("tree_wrap_1", 42, 24, 110), *GREEN), x=-108, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.tube("tree_wrap_2", 42, 24, 110), *GREEN), x=108, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("ratchet_body", 46, 68, 24), *STEEL), x=0, y=-105, z=66))
    parts.append(s3d.at(s3d.material(s3d.box("ratchet_lever", 14, 56, 10), *STEEL), x=0, y=-105, z=90))
    return s3d.assembly("hobby_slackline_ratchet_kit", *parts)
