"""Paladin Sunburst Targe 660x130x660 mm seated at z=0: circular brass dish with twelve radiating sun-ray ridges and a glowing solar core jewel."""
import sand3d as s3d

BRASS = ("brass", "#E2B44C")
LIGHT = ("light", "#FFE878")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.material(s3d.at(s3d.cylinder("targe_dish", 660, 24), z=0), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("targe_rim", 660, 44), z=24), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.cylinder("targe_boss", 180, 60), z=68), *BRASS))
        parts.append(s3d.material(s3d.at(s3d.sphere("solar_core", 110), z=128), *LIGHT))
    for i in range(12):
        parts.append(s3d.material(s3d.at(s3d.box(f"sun_ray_{i}", 24, 180, 24), y=220, z=68, rz=i * 30), *BRASS))
    return s3d.assembly("rpg_shield_brass_sunburst", *parts)
