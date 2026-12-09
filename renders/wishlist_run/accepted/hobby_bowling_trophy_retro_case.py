"""Retro 1960s bowling championship trophy on marble plinth (160x140x320 mm)."""
import sand3d as s3d

MARBLE = ("marble", "#23262C")
BRASS = ("brass", "#E0B43E")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.box("marble_plinth", 160, 140, 40), *MARBLE))
        parts.append(s3d.at(s3d.material(s3d.box("plinth_step", 120, 104, 24), *MARBLE), z=40))
        parts.append(s3d.at(s3d.material(s3d.cylinder("trophy_column", 44, 110), *BRASS), z=64))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cup_foot", 70, 16), *BRASS), z=174))
        parts.append(s3d.at(s3d.material(s3d.cone("trophy_cup", 56, 90, d2=110), *BRASS), z=190))
        parts.append(s3d.at(s3d.material(s3d.sphere("wing_handle_l", 44), *BRASS), x=-62, z=210))
        parts.append(s3d.at(s3d.material(s3d.sphere("wing_handle_r", 44), *BRASS), x=62, z=210))
        parts.append(s3d.at(s3d.material(s3d.sphere("bowler_head", 48), *BRASS), z=272))
    return s3d.assembly("hobby_bowling_trophy_retro_case", *parts)
