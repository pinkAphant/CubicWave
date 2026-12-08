"""Tattered Siege Camp Flagpole 760x480x2140 mm seated at z=0: rock cairn base, slanted pine sapling pole, ragged notched crimson banner."""
import sand3d as s3d

ROCK = ("rock", "#686C70")
PINE = ("pine", "#8E6840")
FABRIC = ("fabric", "#A83828")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cairn_base", 420, 180), *ROCK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cairn_crown", 280, 140), *ROCK), z=180))
        parts.append(s3d.at(s3d.material(s3d.cylinder("sapling_pole", 64, 1960), *PINE), z=280, ry=4))
    parts.append(s3d.at(s3d.material(s3d.box("banner_top", 520, 24, 420), *FABRIC), x=280, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("banner_tail_1", 180, 20, 260), *FABRIC), x=120, z=1460))
    parts.append(s3d.at(s3d.material(s3d.box("banner_tail_2", 160, 20, 220), *FABRIC), x=340, z=1500))
    return s3d.assembly("guild_banner_tattered_siege", *parts)
