"""Vibrating facial jade roller wand with twin stone rollers."""
import sand3d as s3d

BRASS = ("brass", "#D6B254")
MARBLE = ("marble", "#62B078")


def build():
    parts = []
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("knurled_handle", 34, 108), *BRASS), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_collar", 38, 12), *BRASS), z=108))
        parts.append(s3d.at(s3d.material(s3d.cylinder("fork_stem", 12, 24), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.box("fork_bridge", 56, 12, 12), *BRASS), z=144))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roller_left", 24, 42), *MARBLE), x=-16, y=-21, z=150, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("roller_right", 24, 42), *MARBLE), x=16, y=-21, z=150, rx=90))
    return s3d.assembly("massager_facial_jade_wand", *parts)
