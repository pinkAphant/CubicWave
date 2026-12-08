"""Painted white wooden window planter box bursting with red geraniums."""
import sand3d as s3d

PINE = ("pine", "#F4F4F0")
SOIL = ("soil", "#3B281A")
LEAF = ("leaf", "#1F6B38")
VELVET = ("velvet", "#D42626")


def build():
    parts = []
    # Painted white wooden slatted planter box (620 x 180 x 140 at z=0..140)
    parts.append(s3d.at(s3d.material(s3d.box("box_front", 620, 24, 140), *PINE), y=-78, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_back", 620, 24, 140), *PINE), y=78, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_left", 24, 132, 140), *PINE), x=-298, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("box_right", 24, 132, 140), *PINE), x=298, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("soil_bed", 572, 132, 100), *SOIL), z=24))

    # Lush green leaf mounds and red geranium flower clusters
    with s3d.facets(6):
        for i, lx in enumerate([-210, -105, 0, 105, 210]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"leaf_mound_{i}", 110), *LEAF), x=lx, z=110))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"flower_{i}", 64), *VELVET), x=lx, z=196))
        for i, lx in enumerate([-155, -50, 55, 160]):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"flower_hi_{i}", 56), *VELVET), x=lx, y=10, z=204))

    return s3d.assembly("cozy_window_box_geraniums", *parts)
