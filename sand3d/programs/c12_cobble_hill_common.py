"""Continuous cobbled hill profiles with exact 6000 mm run and 1500 mm rise."""
import sand3d as s3d
from c12_rambler_common import profile

MORTAR = ("concrete", "#585754")
COBBLE = ("rock", "#716e68")
COBBLE_DARK = ("rock", "#615e59")
GUTTER = ("rock", "#89857d")
PIECE_META = {"colliderMode": "trimesh"}


def height(kind, y):
    t = (y + 3000) / 6000
    if kind == "slope":
        return 1500 * t
    if kind == "crest":
        return 1500 * (t + t * t - t * t * t)
    return 1500 * (2 * t * t - t * t * t)


def build_hill(kind):
    ys = [-3000 + i * 750 for i in range(9)]
    deck_points = [(y, height(kind, y)) for y in ys]
    deck_points += [(y, height(kind, y) + 80) for y in reversed(ys)]
    parts = [profile(f"{kind}_mortar_deck", deck_points, 5400, MORTAR)]
    for sign, tag in ((-1, "l"), (1, "r")):
        side = [(-3000, 0), (3000, 0)]
        side += [(y, height(kind, y) + 100) for y in reversed(ys)]
        parts.append(profile(f"{kind}_gutter_{tag}", side, 300, GUTTER, x=sign * 2850))
    for i in range(16):
        y0 = -3000 + i * 375 + 20
        y1 = y0 + 330
        z0, z1 = height(kind, y0) + 80, height(kind, y1) + 80
        strip = [(y0, z0), (y1, z1), (y1, z1 + 20), (y0, z0 + 20)]
        parts.append(profile(f"cobble_course_{i:02d}", strip, 5000, COBBLE if i % 2 else COBBLE_DARK))
    return s3d.assembly(f"c12_cobble_hill_{kind}_6x6", *parts)
