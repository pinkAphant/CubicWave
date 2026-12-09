"""Vintage wooden Davos runner sled decked with pine boughs seated at z=0:
steam-bent oak runners, slatted deck, leaf wreath, and brass bells."""
import sand3d as s3d

OAK = ("oak", "#7A4C2A")
LEAF = ("leaf", "#2A5832")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    for sx in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"runner_{sx}", 40, 1080, 30), *OAK), x=sx, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"upright_{sx}", 30, 60, 200), *OAK), x=sx, y=-420, z=30))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}", 30, 60, 120), *OAK), x=sx, y=380, z=30))
    for i in range(5):
        parts.append(s3d.at(s3d.material(s3d.box(f"slat_{i}", 560, 120, 24), *OAK), y=-400 + i * 200, z=150))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("wreath", 260, 40), *LEAF), y=200, z=174))
        for i, bx in enumerate((-150, 0, 150)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"bell_{i}", 70), *BRASS), x=bx, y=-420, z=230))
    return s3d.assembly("wf_euro_alpine_sled_pine", *parts)
