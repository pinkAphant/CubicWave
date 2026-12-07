"""Falador white-marble royal courtyard well with blue roof (1500x1500x2480mm)."""
import sand3d as s3d

CURB_MAT = ('marble', '#E2E6EC')
WOOD_MAT = ('oak', '#7D5936')
ROOF_MAT = ('painted_metal', '#2F5899')
WATER_MAT = ('water', '#3A9AD6')


def build():
    parts = []
    with s3d.facets(8):
        curb = s3d.tube("oct_well_curb", 1280, 900, 800)
        coping = s3d.at(s3d.tube("oct_coping", 1360, 880, 80), z=800)
        water = s3d.at(s3d.cylinder("well_water", 890, 440), z=60)
        parts.extend([s3d.material(curb, *CURB_MAT), s3d.material(coping, *CURB_MAT), s3d.material(water, *WATER_MAT)])
    # Twin support posts + windlass roller + rope and hanging bucket
    for i, sx in enumerate((-1, 1)):
        post = s3d.at(s3d.box("well_post_%d" % i, 110, 110, 1180), x=sx * 540, z=780)
        parts.append(s3d.material(post, *WOOD_MAT))
    with s3d.facets(14):
        roller = s3d.at(s3d.cylinder("windlass_roller", 110, 1080), x=-540, z=1460, ry=90)
        crank = s3d.at(s3d.box("windlass_crank", 32, 32, 200), x=610, z=1460)
        rope = s3d.at(s3d.cylinder("well_rope", 24, 480), z=980)
        bucket = s3d.at(s3d.cone("well_bucket", 220, 240, 260), z=740)
        parts.extend([s3d.material(roller, *WOOD_MAT), s3d.material(crank, *ROOF_MAT), s3d.material(rope, *WOOD_MAT), s3d.material(bucket, *WOOD_MAT)])
    with s3d.facets(8):
        roof = s3d.at(s3d.cone("oct_well_roof", 1560, 520, 80), z=1940)
        fin = s3d.at(s3d.sphere("roof_finial", 96), z=2430)
        parts.extend([s3d.material(roof, *ROOF_MAT), s3d.material(fin, *WOOD_MAT)])
    return s3d.assembly("well_falador_marble", *parts)
