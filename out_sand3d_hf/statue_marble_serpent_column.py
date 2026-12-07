"""Coiled faceted marble serpent wrapping a fluted plaza column at z=0."""
import math
import sand3d as s3d

MARBLE = ("marble", "#F2EFE9")
COPPER = ("copper", "#4A8B74")
CONCRETE = ("concrete", "#8E9296")


def build():
    parts = []
    # Octagonal marble & concrete plinth (d=920, z=0..460)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_base", 920, 240), *MARBLE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("plinth_step", 760, 220), *CONCRETE), z=240))

    # Fluted 12-facet marble Doric shaft & capital (z=460..2320)
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("doric_shaft", 440, 1720), *MARBLE), z=460))
        parts.append(s3d.at(s3d.material(s3d.cone("doric_capital", 440, 140, d2=620), *MARBLE), z=2180))

    # Segmented helical green-patina copper serpent coil ascending 2.5 turns (z=480..2340)
    with s3d.facets(6):
        n_segs = 22
        for i in range(n_segs):
            t = i / (n_segs - 1)
            ang = t * 2.5 * 2 * math.pi
            r = 250
            sx = int(round(r * math.cos(ang)))
            sy = int(round(r * math.sin(ang)))
            sz = int(round(480 + t * 1840))
            seg_d = int(round(130 - t * 24))
            seg = s3d.material(s3d.sphere(f"serpent_coil_{i+1}", seg_d), *COPPER)
            parts.append(s3d.at(seg, x=sx, y=sy, z=sz))

    # Hooded diamond-faceted serpent head poised atop column capital (z=2310..2650)
    parts.append(s3d.at(s3d.material(s3d.box("serpent_neck_post", 140, 140, 180), *COPPER), y=40, z=2310))
    parts.append(s3d.at(s3d.material(s3d.box("serpent_hood", 280, 110, 170), *COPPER), y=40, z=2460))
    parts.append(s3d.at(s3d.material(s3d.wedge("serpent_head", 160, 220, 120, top=40), *COPPER), y=-30, z=2530))

    return s3d.assembly("statue_marble_serpent_column", *parts)
