"""Stylized low-poly truss rig (cantilever foh truss) seated at z=0 (2600x1400x2900 mm).

Rear-ballasted `steel` (#383e45) truss mast with cantilevered forward boom holding 4 stage floodlights over FOH.
"""
import sand3d as s3d

STEEL = ("steel", "#383E45")
CONCRETE = ("concrete", "#7A8088")
LIGHT = ("light", "#FFE28A")


def build():
    parts = []
    # Rear ballast block + truss mast
    parts.append(s3d.material(s3d.box("ballast_block", 1200, 700, 400), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("mast_chord_1", 120, 120, 2500), *STEEL), x=-450, y=350, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("mast_chord_2", 120, 120, 2500), *STEEL), x=450, y=350, z=400))
    for bz in range(600, 2800, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"mast_rung_{bz}", 900, 80, 80), *STEEL), y=350, z=bz))
    # Cantilevered forward boom
    parts.append(s3d.at(s3d.material(s3d.box("boom_chord_1", 120, 1400, 120), *STEEL), x=-450, y=-300, z=2780))
    parts.append(s3d.at(s3d.material(s3d.box("boom_chord_2", 120, 1400, 120), *STEEL), x=450, y=-300, z=2780))
    for by in range(-900, 300, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"boom_rung_{by}", 900, 80, 80), *STEEL), y=by, z=2780))
    # 4 stage floodlights on the boom
    with s3d.facets(8):
        for lx in (-300, 300):
            for ly in (-800, -200):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"flood_{lx}_{ly}", 220, 180), *LIGHT), x=lx, y=ly, z=2600))
    return s3d.assembly("ev_truss_rig_cantilever_foh_truss", *parts)
