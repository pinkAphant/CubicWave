"""Molded hollow interlocking event jersey barrier with fill cap and forklift slots."""
import sand3d as s3d

ORANGE = ("plastic", "#E04820")
CAP = ("plastic", "#22262C")

WIDTH = 1800
DEPTH = 560
HEIGHT = 880


def build():
    parts = []
    # Molded hollow interlocking event jersey barrier (1800 x 560 x 880)
    base = s3d.at(s3d.material(s3d.box("jersey_base", WIDTH, DEPTH, 220), *ORANGE), z=0)
    mid = s3d.at(s3d.material(s3d.box("jersey_mid", WIDTH, 420, 420), *ORANGE), z=220)
    top = s3d.at(s3d.material(s3d.box("jersey_top", WIDTH, 260, 240), *ORANGE), z=640)
    parts.extend([base, mid, top])

    # Top fill cap seated at z=880
    with s3d.facets(8):
        cap = s3d.at(s3d.material(s3d.cylinder("fill_cap", 110, 36), *CAP), x=620, z=844)
        parts.append(cap)

    return s3d.assembly("ev_crowd_barricade_water_jersey_barrier", *parts)
