"""Weighted tabletop brass V-cut cigar cutter seated at z=0 with spring-loaded lever and steel blade housing."""
import sand3d as s3d

BRASS = ("brass", "#c29a3e")
STEEL = ("steel", "#383d43")


def build():
    parts = []
    # Weighted brass base plate seated at z=0
    base = s3d.at(s3d.material(s3d.box("cutter_base", 72, 44, 14), *BRASS), z=0)
    parts.append(base)

    # Steel blade housing ring
    with s3d.facets(8):
        housing = s3d.at(s3d.material(s3d.tube("blade_housing", 42, 26, 18), *STEEL), x=-8, z=14)
        parts.append(housing)

    # Spring-loaded press lever
    lever = s3d.at(s3d.material(s3d.box("press_lever", 24, 16, 10), *BRASS), x=16, z=26)
    parts.append(lever)

    return s3d.assembly("cigar_cutter_v_cut", *parts)
