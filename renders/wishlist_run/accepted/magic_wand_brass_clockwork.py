"""Clockwork Tinkerer Wand 90x90x420 mm seated at z=0: copper grip tube, brass cogwheel guard, glowing cyan filament bulb tip."""
import sand3d as s3d

COPPER = ("copper", "#C46E38")
BRASS = ("brass", "#D8A84E")
CYAN = ("light", "#38E8FF")


def build():
    parts = []
    with s3d.facets(10):
        parts.append(s3d.material(s3d.cylinder("grip_tube", 28, 240), *COPPER))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cog_guard", 90, 22), *BRASS), z=230))
        parts.append(s3d.at(s3d.material(s3d.sphere("filament_bulb", 64), *CYAN), z=356))
    return s3d.assembly("magic_wand_brass_clockwork", *parts)
