"""Symmetric concrete funbox with chrome up-flat-down rail and side ledge."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#d6d2c6")
CHROME = ("chrome", "#ccd4dc")
STEEL = ("brushed_steel", "#b5bcc4")


def _profile(name, yz, width, x):
    return s3d.at(s3d.extrude(name, s3d.poly([(-z, y) for y, z in yz]), width), ry=90, x=x - width // 2)


def build():
    parts = [s3d.material(s3d.at(s3d.box("funbox_base_slab", 3000, 6000, 200), z=0), *CONCRETE)]
    parts.append(s3d.material(s3d.at(s3d.box("flat_tabletop", 2240, 1600, 720), z=200), *CONCRETE))
    for side in (-1, 1):
        yz = [(side * 800, 200), (side * 2580, 200), (side * 800, 920)]
        parts.append(s3d.material(_profile(f"twenty_two_degree_bank_{side}", yz, 2240, 0), *CONCRETE))
    rail_points = [(0, -2050, 620), (0, -650, 1350), (0, 650, 1350), (0, 2050, 620)]
    with s3d.facets(12):
        for i in range(3):
            parts.append(s3d.material(s3d.wire(f"chrome_up_flat_down_rail_{i}", rail_points[i:i + 2], 60), *CHROME))
        for i, (x, y, z) in enumerate(rail_points[1:3]):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"tabletop_rail_post_{i}", 50, 430), x=x, y=y, z=920), *CHROME))
    ledge_yz = [(-2050, 200), (-650, 200), (-650, 1080), (650, 1080), (2050, 200)]
    parts.append(s3d.material(_profile("matching_concrete_side_grind_ledge", ledge_yz, 320, -1320), *CONCRETE))
    ledge_points = [(-1320, -2050, 230), (-1320, -650, 1100), (-1320, 650, 1100), (-1320, 2050, 230)]
    for i in range(3):
        parts.append(s3d.material(s3d.wire(f"brushed_steel_side_ledge_edge_{i}", ledge_points[i:i + 2], 40), *STEEL))
    return s3d.assembly("c12_skate_rail_aframe_3x6", *parts)
