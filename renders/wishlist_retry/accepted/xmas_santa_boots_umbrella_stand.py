"""Glazed ceramic Santa boot floor caddy with brass buckle and fur cuff."""
import sand3d as s3d

CERAMIC = ("ceramic", "#1E2226")
BRASS = ("brass", "#D4A843")
SNOW = ("snow", "#FAF7F2")

WIDTH = 260
DEPTH = 290
HEIGHT = 440


def build():
    parts = []
    with s3d.facets(8):
        sole = s3d.at(s3d.material(s3d.box("boot_sole", WIDTH, DEPTH, 24), *CERAMIC), z=0)
        toe = s3d.at(s3d.material(s3d.box("boot_toe", 240, 230, 100), *CERAMIC), y=-30, z=24)
        shaft = s3d.at(s3d.material(s3d.box("boot_shaft", 220, 210, 270), *CERAMIC), y=20, z=124)
        cuff = s3d.at(s3d.material(s3d.box("snow_fur_cuff", 260, 250, 46), *SNOW), y=20, z=394)
        buckle = s3d.at(s3d.material(s3d.box("brass_buckle_strap", 240, 24, 48), *BRASS), y=-90, z=220)
        parts.extend([sole, toe, shaft, cuff, buckle])
    return s3d.assembly("xmas_santa_boots_umbrella_stand", *parts)
