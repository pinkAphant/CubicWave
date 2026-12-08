"""Slatted pine milk-crate packed with 12-inch vinyl LP sleeves (360x340x310 mm)."""
import sand3d as s3d

PINE = ("pine", "#B88648")
JACKET_COLORS = ["#D42626", "#2A68C8", "#E5B83B", "#1E2024", "#2E8C4E", "#E8E2D0"]


def build():
    parts = []
    # 4 corner posts (36x36) at z=0..310
    for i, (px, py) in enumerate([(-162, -152), (162, -152), (-162, 152), (162, 152)]):
        parts.append(s3d.at(s3d.material(s3d.box("crate_post_%d" % i, 36, 36, 310), *PINE), x=px, y=py, z=0))

    # Bottom slats at z=12..30
    for i, sy in enumerate([-120, -40, 40, 120]):
        parts.append(s3d.at(s3d.material(s3d.box("bottom_slat_%d" % i, 320, 60, 18), *PINE), y=sy, z=12))

    # Side slats on front/back (y=+-152) and left/right (x=+-162) at z=40..290
    for i, sz in enumerate([55, 125, 195, 265]):
        parts.append(s3d.at(s3d.material(s3d.box("slat_front_%d" % i, 320, 16, 48), *PINE), y=-152, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box("slat_back_%d" % i, 320, 16, 48), *PINE), y=152, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box("slat_left_%d" % i, 16, 268, 48), *PINE), x=-162, z=sz))
        parts.append(s3d.at(s3d.material(s3d.box("slat_right_%d" % i, 16, 268, 48), *PINE), x=162, z=sz))

    # 12 colorful vinyl LP jackets standing upright inside
    with s3d.facets(4):
        for i in range(12):
            hx = -132 + i * 24
            mat = ("fabric", JACKET_COLORS[i % len(JACKET_COLORS)])
            parts.append(s3d.at(s3d.material(s3d.box("vinyl_lp_%d" % i, 14, 300, 296), *mat), x=hx, z=30))

    return s3d.assembly("hobby_vinyl_crate_slatted_wood", *parts)
