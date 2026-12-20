"""Alchemist Stone Fume Hood 1200x760x1920 mm seated at z=0: rock hearth bench, sloped copper exhaust canopy, steel flue pipe, glowing ember bed."""
import sand3d as s3d

ROCK = ("rock", "#686A6E")
COPPER = ("copper", "#985838")
STEEL = ("steel", "#2E3238")
EMBER = ("light", "#FFAA22")


def build():
    parts = []
    # rock hearth bench with carved ember cavity
    bench = s3d.at(s3d.box("hearth_bench", 1200, 760, 820), z=0)
    cavity = s3d.at(s3d.box("ember_cavity", 640, 420, 120), z=700)
    parts.append(s3d.material(s3d.cut(bench, cavity), *ROCK))
    # glowing ember bed seated in the cavity
    parts.append(s3d.material(s3d.at(s3d.box("ember_bed", 600, 380, 100), z=700), *EMBER))
    # sloped copper exhaust canopy
    parts.append(s3d.material(s3d.at(s3d.wedge("exhaust_canopy", 1200, 760, 560), z=820), *COPPER))
    # steel flue pipe rising from the canopy
    with s3d.facets(8):
        parts.append(s3d.material(s3d.at(s3d.cylinder("flue_pipe", 220, 540), z=1380), *STEEL))
    return s3d.assembly("alchemy_sulfuric_fume_hood", *parts)
