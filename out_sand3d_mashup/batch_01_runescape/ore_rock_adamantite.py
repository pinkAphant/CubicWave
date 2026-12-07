"""Adamantite ore crag with rugged forest-green metallic seams (1040x960x900mm)."""
import sand3d as s3d

ROCK_MAT = ('rock', '#4F5752')
ORE_MAT = ('painted_metal', '#3B7A4F')
SUB_MAT = ('rock', '#3E4540')


def build():
    parts = []
    with s3d.facets(7):
        base = s3d.chamfer(s3d.box("crag_base", 960, 880, 432), 64)
        peak1 = s3d.at(s3d.cone("crag_peak_1", 665, 666, 140), x=-120, y=60, z=234, ry=-8)
        peak2 = s3d.at(s3d.cone("crag_peak_2", 561, 558, 120), x=190, y=-110, z=198, ry=12)
        parts.extend([s3d.material(base, *ROCK_MAT), s3d.material(peak1, *ROCK_MAT), s3d.material(peak2, *SUB_MAT)])
    # Protruding metallic ore veins and nodules
    for i, (ox, oy, oz, s, rx, ry) in enumerate(((-190, -220, 290, 140, 18, -22), (180, -200, 340, 150, 14, 24), (20, -260, 210, 130, 26, 6), (-140, 190, 380, 135, -20, -16), (170, 170, 310, 125, -18, 20), (0, 20, 612, 145, 8, -10))):
        vein = s3d.at(s3d.chamfer(s3d.box("ore_vein_%d" % i, s, int(s * 0.78), int(s * 0.72)), 18), x=ox, y=oy, z=oz, rx=rx, ry=ry)
        parts.append(s3d.material(vein, *ORE_MAT))
    return s3d.assembly("ore_rock_adamantite", *parts)
