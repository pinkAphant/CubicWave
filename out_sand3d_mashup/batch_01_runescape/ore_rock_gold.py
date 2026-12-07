"""Gold nugget ore boulder with rich gleaming gold seams (980x920x800mm)."""
import sand3d as s3d

ROCK_MAT = ('rock', '#6B645A')
ORE_MAT = ('brass', '#F0C438')
SUB_MAT = ('rock', '#575148')


def build():
    parts = []
    with s3d.facets(7):
        base = s3d.chamfer(s3d.box("crag_base", 900, 840, 384), 64)
        peak1 = s3d.at(s3d.cone("crag_peak_1", 627, 592, 140), x=-120, y=60, z=208, ry=-8)
        peak2 = s3d.at(s3d.cone("crag_peak_2", 529, 496, 120), x=190, y=-110, z=176, ry=12)
        parts.extend([s3d.material(base, *ROCK_MAT), s3d.material(peak1, *ROCK_MAT), s3d.material(peak2, *SUB_MAT)])
    # Protruding metallic ore veins and nodules
    for i, (ox, oy, oz, s, rx, ry) in enumerate(((-190, -220, 290, 140, 18, -22), (180, -200, 340, 150, 14, 24), (20, -260, 210, 130, 26, 6), (-140, 190, 380, 135, -20, -16), (170, 170, 310, 125, -18, 20), (0, 20, 544, 145, 8, -10))):
        vein = s3d.at(s3d.chamfer(s3d.box("ore_vein_%d" % i, s, int(s * 0.78), int(s * 0.72)), 18), x=ox, y=oy, z=oz, rx=rx, ry=ry)
        parts.append(s3d.material(vein, *ORE_MAT))
    return s3d.assembly("ore_rock_gold", *parts)
