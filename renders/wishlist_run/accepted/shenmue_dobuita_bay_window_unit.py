"""Weathered cedar and slate projecting bay window with planter and tiled mini-roof."""
import sand3d as s3d

CEDAR = ("pine", "#6E472B")
SLATE = ("rock", "#3B424C")
GLASS = ("glass", "#88B8D8")
SOIL = ("soil", "#4A3626")
LEAF = ("leaf", "#3A7A3E")


def build():
    parts = []
    # Projecting wooden bay window frame seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bay_sill", 500, 1350, 60), *CEDAR), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bay_top", 500, 1350, 60), *CEDAR), z=1340))
    parts.append(s3d.at(s3d.material(s3d.box("bay_post_l", 60, 60, 1280), *CEDAR), x=220, y=-645, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("bay_post_r", 60, 60, 1280), *CEDAR), x=220, y=645, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("bay_mullion", 40, 40, 1280), *CEDAR), x=220, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("bay_glass", 16, 1230, 1280), *GLASS), x=220, z=60))

    # Projecting planter box with soil and leafy shrub
    parts.append(s3d.at(s3d.material(s3d.box("planter_box", 220, 620, 260), *CEDAR), x=340, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("planter_soil", 180, 580, 30), *SOIL), x=340, z=310))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_leaf", 220), *LEAF), x=340, z=320))

    # Slate tiled mini-roof overhanging the bay
    parts.append(s3d.at(s3d.material(s3d.wedge("bay_roof", 500, 1400, 120, top=60), *SLATE), x=250, z=1280))
    return s3d.assembly("shenmue_dobuita_bay_window_unit", *parts)
