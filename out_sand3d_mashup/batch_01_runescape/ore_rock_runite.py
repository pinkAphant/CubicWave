"""Runite ore monolith with vivid cyan-teal crystalline veins (1060x980x960mm)."""
import sand3d as s3d

ROCK_MAT = ('rock', '#49545C')
ORE_MAT = ('painted_metal', '#36B5CC')
SUB_MAT = ('light', '#5CE6FF')


def build():
    parts = []
    with s3d.facets(7):
        base = s3d.cone("spire_base", 1060, 403, 678)
        spire = s3d.at(s3d.cone("spire_peak", 678, 595, 120), z=364)
        butt1 = s3d.at(s3d.cone("spire_butt_1", 420, 576, 90), x=-240, y=-160, z=40, ry=-10)
        butt2 = s3d.at(s3d.cone("spire_butt_2", 380, 518, 80), x=250, y=150, z=40, ry=10)
        parts.extend([s3d.material(base, *ROCK_MAT), s3d.material(spire, *ROCK_MAT), s3d.material(butt1, *SUB_MAT), s3d.material(butt2, *SUB_MAT)])
    # Protruding metallic ore veins and nodules
    for i, (ox, oy, oz, s, rx, ry) in enumerate(((-190, -220, 290, 140, 18, -22), (180, -200, 340, 150, 14, 24), (20, -260, 210, 130, 26, 6), (-140, 190, 380, 135, -20, -16), (170, 170, 310, 125, -18, 20), (0, 20, 652, 145, 8, -10))):
        vein = s3d.at(s3d.chamfer(s3d.box("ore_vein_%d" % i, s, int(s * 0.78), int(s * 0.72)), 18), x=ox, y=oy, z=oz, rx=rx, ry=ry)
        parts.append(s3d.material(vein, *ORE_MAT))
    return s3d.assembly("ore_rock_runite", *parts)
