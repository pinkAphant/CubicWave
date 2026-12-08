"""Carved Nordic standing runestone with red serpent knotwork."""
import sand3d as s3d

CONCRETE = ("concrete", "#7A7D80")
RED = ("painted_metal", "#B82020")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("stone_plinth", 680, 120), *CONCRETE), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("runestone_slab", 520, 1330, d2=220), *CONCRETE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("serpent_knot", 180, 24), *RED), y=-220, z=780, rx=90))
        parts.append(s3d.at(s3d.material(s3d.box("rune_bar_1", 36, 24, 320), *RED), y=-240, z=420))
        parts.append(s3d.at(s3d.material(s3d.box("rune_bar_2", 180, 24, 36), *RED), y=-240, z=620))
    return s3d.assembly("wf_carnival_rune_festival_stone", *parts)
