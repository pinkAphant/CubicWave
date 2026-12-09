"""Striped retro beach umbrella on weighted base seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#D8D4CC")
OAK = ("oak", "#B88A52")
RED = ("fabric", "#D82228")
WHITE = ("fabric", "#FFFFFF")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_base", 480, 120), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 64, 2130), *OAK), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_canopy", 1950, 320, d2=120), *RED), z=1930))
        for i in range(8):
            parts.append(s3d.at(s3d.material(s3d.wedge(f"canopy_panel_{i}", 220, 220, 220), *WHITE), x=0, y=0, z=1930, rz=i * 45))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tassel_{i}", 24, 120), *WHITE), x=975, y=0, z=1810, rz=i * 45))
    return s3d.assembly("sd_beach_umbrella_striped_fringe_stand", *parts)
