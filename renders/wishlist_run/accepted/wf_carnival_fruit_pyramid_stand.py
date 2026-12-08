"""Tropical pineapple & mango market stand heaped with spiky pineapples."""
import sand3d as s3d

PINE = ("pine", "#C49B63")
LEAF = ("leaf", "#F5C518")
PAPAYA = ("leaf", "#E87A38")
STEEL = ("brushed_steel", "#B8C0C8")

WIDTH = 1100
DEPTH = 740
HEIGHT = 1380


def build():
    parts = []
    # Slanted pine bin rack (z=0..760)
    for sx in (-480, 480):
        for sy in (-300, 300):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 64, 64, 720), *PINE), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bin_floor", WIDTH, DEPTH, 48), *PINE), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bin_front", WIDTH, 44, 260), *PINE), y=-348, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bin_back", WIDTH, 44, 340), *PINE), y=348, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bin_side_l", 44, DEPTH, 300), *PINE), x=-528, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("bin_side_r", 44, DEPTH, 300), *PINE), x=528, z=220))

    # Heaped spiky pineapples & papayas (z=268..760)
    with s3d.facets(6):
        for px in (-320, -110, 100, 310):
            for py in (-140, 80):
                parts.append(s3d.at(s3d.material(s3d.sphere(f"pine_{px}_{py}", 160), *LEAF), x=px, y=py, z=268))
                parts.append(s3d.at(s3d.material(s3d.cone(f"crown_{px}_{py}", 110, 140, d2=20), *PINE), x=px, y=py, z=408))
        for px in (-210, 0, 210):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"papaya_{px}", 130), *PAPAYA), x=px, y=-20, z=420))

    # Overhead striped canopy mast & awning (z=760..1380)
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_l", 56, 56, 620), *STEEL), x=-480, y=280, z=760))
    parts.append(s3d.at(s3d.material(s3d.box("canopy_post_r", 56, 56, 620), *STEEL), x=480, y=280, z=760))
    parts.append(s3d.at(s3d.material(s3d.wedge("canopy_roof", WIDTH, DEPTH, 180, top=220), *LEAF), z=1200))

    return s3d.assembly("wf_carnival_fruit_pyramid_stand", *parts)
