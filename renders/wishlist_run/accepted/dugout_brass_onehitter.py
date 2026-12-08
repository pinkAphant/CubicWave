"""Swivel-top `walnut` (#6e4a2e) dugout box seated at z=0 with `brass` (#c49c42) swivel lid and protruding bat pipe."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4A2E")
BRASS = ("brass", "#C49C42")


def build():
    parts = []
    # Hollowed walnut dugout box (68 x 24 x 72 mm)
    box_outer = s3d.at(s3d.material(s3d.box("dugout_box", 68, 24, 72), *WALNUT), z=0)
    box_cut = s3d.at(s3d.box("dugout_cut", 56, 14, 64), z=10)
    parts.append(s3d.cut(box_outer, box_cut))

    # Brass swivel lid seated on top at z=72
    lid = s3d.at(s3d.material(s3d.box("brass_swivel_lid", 68, 24, 10), *BRASS), z=72)
    parts.append(lid)

    # Protruding brass bat pipe on +X side (reaches x=+76 -> total width 144 mm)
    with s3d.facets(8):
        pipe = s3d.at(s3d.material(s3d.cylinder("bat_pipe", 16, 42), *BRASS), x=34, z=36, ry=90)
        parts.append(pipe)

    return s3d.assembly("dugout_brass_onehitter", *parts)
