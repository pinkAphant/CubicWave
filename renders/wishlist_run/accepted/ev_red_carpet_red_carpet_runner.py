"""Stylized low-poly red-carpet VIP runner with brass threshold bars."""
import sand3d as s3d

WIDTH = 1500
LENGTH = 3000
HEIGHT = 36
VELVET = ("velvet", "#a81820")
BRASS = ("brass", "#d4a83a")


def build():
    s3d.facets(12)
    runner = s3d.at(s3d.material(s3d.box("plush_velvet_runner", WIDTH, LENGTH - 40, HEIGHT), *VELVET), z=0)
    bars = []
    for name, y in (("threshold_bar_front", -1475), ("threshold_bar_back", 1475)):
        bar = s3d.material(s3d.box(name, WIDTH, 50, HEIGHT), *BRASS)
        bars.append(s3d.at(s3d.chamfer(bar, 8), y=y, z=0))
    return s3d.assembly("ev_red_carpet_red_carpet_runner", runner, *bars)
