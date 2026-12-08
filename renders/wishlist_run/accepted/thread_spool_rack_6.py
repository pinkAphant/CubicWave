"""Angled pine six-peg sewing thread rack with six colorful spools."""
import sand3d as s3d

WIDTH = 215
DEPTH = 118
HEIGHT = 165
BASE_H = 18
PEG_H = 105
SPOOL_H = 42

PINE = ("pine", "#B88A56")
THREAD_COLORS = [
    ("fabric", "#D93838"),
    ("fabric", "#3878C9"),
    ("fabric", "#E8C438"),
    ("fabric", "#3E9E54"),
    ("fabric", "#9E48C4"),
    ("fabric", "#F0F2F5"),
]


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("rack_base", WIDTH, DEPTH, BASE_H), *PINE), z=0)
    parts.append(base)

    with s3d.facets(8):
        for i in range(6):
            x = -80 + i * 32
            peg = s3d.at(s3d.material(s3d.cylinder(f"peg_{i}", 10, PEG_H), *PINE), x=x, y=0, z=BASE_H)
            parts.append(peg)
            spool = s3d.at(s3d.material(s3d.cylinder(f"thread_spool_{i}", 24, SPOOL_H), *THREAD_COLORS[i]), x=x, y=0, z=BASE_H + 20)
            parts.append(spool)

    return s3d.assembly("thread_spool_rack_6", *parts)
