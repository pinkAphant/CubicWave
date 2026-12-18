"""Painted white wooden window planter box bursting with red geraniums."""
import sand3d as s3d

PINE = ("pine", "#F4F4F0")
SOIL = ("soil", "#3B281A")
LEAF = ("leaf", "#1F6B38")
VELVET = ("velvet", "#D42626")


def build():
    parts = []
    # Painted white wooden planter box (620 x 180 x 140)
    parts.append(s3d.at(s3d.material(s3d.box("box_floor", 620, 180, 20), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_front", 620, 20, 120), *PINE), y=-80, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("box_back", 620, 20, 120), *PINE), y=80, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("box_left", 20, 140, 120), *PINE), x=-300, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("box_right", 20, 140, 120), *PINE), x=300, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 580, 140, 40), *SOIL), z=20))

    # Lush green leaf mounds and red geranium clusters
    with s3d.facets(6):
        for lx in (-220, -110, 0, 110, 220):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"leaf_mound_{lx}", 110), *LEAF), x=lx, z=60))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"flower_{lx}", 64), *VELVET), x=lx, z=140))
    return s3d.assembly("cozy_window_box_geraniums", *parts)
