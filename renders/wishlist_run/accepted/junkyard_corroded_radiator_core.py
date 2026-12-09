"""Corroded brass-and-copper car radiator with finned core and bent inlet neck."""
import sand3d as s3d

COPPER = ("copper", "#7A5842")
BRASS = ("brass", "#8E7648")


def build():
    parts = []
    # Copper finned core seated at z=0 (740 x 100 x 540)
    core = s3d.at(s3d.material(s3d.box("radiator_core", 740, 100, 540), *COPPER), z=0)
    parts.append(core)

    # Brass top and bottom tanks (740 x 140 x 40)
    bot_tank = s3d.at(s3d.material(s3d.box("radiator_bot_tank", 740, 140, 40), *BRASS), z=0)
    top_tank = s3d.at(s3d.material(s3d.box("radiator_top_tank", 740, 140, 40), *BRASS), z=500)
    parts.extend([bot_tank, top_tank])

    # Bent inlet neck on top (z = 500..540)
    with s3d.facets(10):
        neck = s3d.at(s3d.material(s3d.cylinder("radiator_inlet_neck", 48, 40), *BRASS), x=-240, y=0, z=500)
        parts.append(neck)

    return s3d.assembly("junkyard_corroded_radiator_core", *parts)
