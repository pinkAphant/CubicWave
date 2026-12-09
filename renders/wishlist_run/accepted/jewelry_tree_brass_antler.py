"""Branching brass stag-antler jewelry tree on a marble oval ring dish."""
import sand3d as s3d

BRASS = ("brass", "#D6B04A")
MARBLE = ("marble", "#EAECEF")


def build():
    parts = []
    with s3d.facets(16):
        dish = s3d.at(s3d.material(s3d.cylinder("marble_oval_ring_dish", 135, 18), *MARBLE), z=0)
        parts.append(dish)
        stem = s3d.at(s3d.material(s3d.cylinder("antler_trunk_stem", 24, 155), *BRASS), z=18)
        parts.append(stem)

    # Symmetric branching antler tines (stepped in Y to avoid coplanar z-fighting)
    for side in (-1, 1):
        arm = s3d.at(s3d.material(s3d.box(f"antler_main_arm_{side}", 12, 12, 95), *BRASS), x=side * 38, y=side * 2, z=115, ry=side * 38)
        tine = s3d.at(s3d.material(s3d.box(f"antler_outer_tine_{side}", 10, 10, 75), *BRASS), x=side * 78, y=side * 4, z=175, ry=side * 18)
        parts.extend([arm, tine])

    center_tine = s3d.at(s3d.material(s3d.box("antler_center_tine", 12, 12, 85), *BRASS), z=170)
    parts.append(center_tine)

    return s3d.assembly("jewelry_tree_brass_antler", *parts)
