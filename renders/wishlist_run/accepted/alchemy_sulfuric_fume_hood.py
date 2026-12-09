"""Alchemist Stone Fume Hood 1200x760x1920 mm seated at z=0: rock hearth bench, sloped copper exhaust canopy, steel flue pipe, glowing ember bed."""
import sand3d as s3d

ROCK = ("rock", "#686A6E")
COPPER = ("copper", "#985838")
STEEL = ("steel", "#2E3238")
EMBER = ("light", "#FFAA22")


def build():
    parts = []
    # rock hearth bench with carved ember cavity
    bench = s3d.box("hearth_bench", 1200, 760, 860)
    bench = s3d.at(bench, z=0)
    bench = s3d.cut(bench, s3d.at(s3d.box("ember_cavity", 700, 420, 200), z=660))
    parts.append(s3d.material(bench, *ROCK))
    # glowing ember bed inside cavity
    parts.append(s3d.material(s3d.at(s3d.box("ember_bed", 660, 380, 120), z=660), *EMBER))
    # sloped copper exhaust canopy
    canopy = s3d.wedge("exhaust_canopy", 1200, 760, 420)
    canopy = s3d.at(canopy, z=860)
    parts.append(s3d.material(canopy, *COPPER))
    # steel flue pipe rising from canopy to 1920
    with s3d.facets(8):
        flue = s3d.cylinder("flue_pipe", 220, 640)
        flue = s3d.at(flue, x=300, y=120, z=1280)
        parts.append(s3d.material(flue, *STEEL))
    return s3d.assembly("alchemy_sulfuric_fume_hood", *parts)
