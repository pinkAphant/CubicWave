"""Pocket retractable round spring tape measure with leather case and brass rewind button."""
import sand3d as s3d

LEATHER = ("leather", "#6E4428")
BRASS = ("brass", "#D6B04A")
FABRIC = ("fabric", "#F2D848")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("leather_case", 54, 18), *LEATHER), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rewind_button", 18, 10), *BRASS), z=18))
    parts.append(s3d.at(s3d.material(s3d.box("tape_tab", 14, 10, 10), *FABRIC), x=20, y=0, z=4))
    return s3d.assembly("tape_measure_retract_round", *parts)
