"""ev_canopy_tent_peaked_pagoda_tent — 3000x3000x3000 mm stylized low-poly canopy tent (peaked pagoda tent).

High-peak `aluminium` (#c4ccd4) frame tent with tensioned white `fabric` (#f2efe8) spire canopy and scalloped valance.
"""
import sand3d as s3d

ALU = ("aluminium", "#c4ccd4")
FABRIC = ("fabric", "#f2efe8")
TRIM = ("painted_metal", "#2e6b5e")

W, D, H = 3000, 3000, 3000


def build():
    parts = []
    with s3d.facets(8):
        for i, (x, y) in enumerate(((-1400, -1400), (1400, -1400), (1400, 1400), (-1400, 1400))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("corner_post_%d" % i, 90, 2200), *ALU), x=x, y=y, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_mast", 110, H), *ALU), z=0))
    # tensioned fabric spire canopy: 12-gon cone, eave at z=2200, peak at z=3000
    parts.append(s3d.at(s3d.material(s3d.cone("spire_canopy", 3000, 800, d2=0), *FABRIC), z=2200))
    # scalloped valance ring around the eave
    with s3d.facets(6):
        parts.append(s3d.at(s3d.material(s3d.tube("valance_ring", 2960, 2860, 220), *TRIM), z=2000))
    return s3d.assembly("ev_canopy_tent_peaked_pagoda_tent", *parts)
