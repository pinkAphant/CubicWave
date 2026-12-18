"""Horizontal split pine bamboo incense box seated at z=0 with perforated brass inlay top and end-cap slide."""
import sand3d as s3d

PINE = ("pine", "#B48C54")
BRASS = ("brass", "#D6A84C")
BAMBOO = ("oak", "#8C6239")


def build():
    parts = []
    # Horizontal split bamboo/pine incense holder resting flat at z=0
    parts.append(s3d.at(s3d.material(s3d.box("bamboo_base", 220, 48, 48), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("brass_inlay", 180, 24, 10), *BRASS), z=48))
    parts.append(s3d.at(s3d.material(s3d.box("end_cap", 20, 48, 48), *BAMBOO), x=110, z=0))
    return s3d.assembly("incense_bamboo_tube", *parts)
