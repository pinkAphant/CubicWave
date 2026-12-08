"""Quilted velvet travel jewelry case with brass zipper and four compartments."""
import sand3d as s3d

VELVET = ("velvet", "#3A6858")
BRASS = ("brass", "#D6B04A")
LINER = ("velvet", "#244438")

WIDTH = 105
DEPTH = 105
HEIGHT = 48


def build():
    parts = []
    # Hollowed velvet case base (z=0..42)
    base_outer = s3d.at(s3d.material(s3d.box("case_base", WIDTH, DEPTH, 42), *VELVET), z=0)
    base_cav = s3d.at(s3d.box("case_cavity", 91, 91, 34), z=10)
    case_base = s3d.cut(base_outer, base_cav)
    parts.append(case_base)

    # Four inner compartment dividers (z=10..42)
    div_v = s3d.at(s3d.material(s3d.box("divider_v", 8, 91, 32), *LINER), z=10)
    div_h = s3d.at(s3d.material(s3d.box("divider_h", 91, 8, 32), *LINER), z=10)
    parts.extend([div_v, div_h])

    # Brass zipper track around top perimeter (z=42..48)
    zip_f = s3d.at(s3d.material(s3d.box("zipper_front", WIDTH, 10, 6), *BRASS), y=-47, z=42)
    zip_b = s3d.at(s3d.material(s3d.box("zipper_back", WIDTH, 10, 6), *BRASS), y=47, z=42)
    zip_l = s3d.at(s3d.material(s3d.box("zipper_left", 10, 85, 6), *BRASS), x=-47, z=42)
    zip_r = s3d.at(s3d.material(s3d.box("zipper_right", 10, 85, 6), *BRASS), x=47, z=42)
    parts.extend([zip_f, zip_b, zip_l, zip_r])

    # Brass zipper pull tab
    pull = s3d.at(s3d.material(s3d.box("zipper_pull", 14, 10, 10), *BRASS), x=32, y=-48, z=38)
    parts.append(pull)

    return s3d.assembly("travel_jewelry_zip_case", *parts)
