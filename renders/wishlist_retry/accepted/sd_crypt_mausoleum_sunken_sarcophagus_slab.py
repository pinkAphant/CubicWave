"""Raised stone sarcophagus with a heavy sliding lid and brass corner rings."""
import sand3d as s3d

WIDTH = 1100
DEPTH = 2000
HEIGHT = 780
ROCK = ("rock", "#606366")
CONCRETE = ("concrete", "#7A7D80")
BRASS = ("brass", "#B88A38")


def build():
    with s3d.facets(8):
        base = s3d.chamfer(s3d.at(s3d.box("carved_sunken_coffin_base", WIDTH, DEPTH, 620), z=0), 20)
        cavity = s3d.at(s3d.box("coffin_interior_cavity", 900, 1800, 220), z=420)
        base = s3d.material(s3d.cut(base, cavity), *ROCK)
        lid = s3d.chamfer(s3d.at(s3d.box("heavy_beveled_sliding_lid", WIDTH, DEPTH, 160), z=620), 24)
        lid = s3d.material(lid, *CONCRETE)
        s3d.joint("lid_slide", lid, on=s3d.bbox(base, "+Z"), kind="prismatic", axis="X", range=(0, 900))
        rings = []
        for x in (-450, 450):
            for y in (-900, 900):
                rings.append(s3d.at(s3d.material(s3d.torus(f"brass_corner_ring_{x}_{y}", 120, 20), *BRASS), x=x, y=y, z=620))
    return s3d.assembly("sd_crypt_mausoleum_sunken_sarcophagus_slab", base, lid, *rings)
