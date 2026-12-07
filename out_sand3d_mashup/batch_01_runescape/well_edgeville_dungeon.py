"""Edgeville stone dungeon well with open iron grate frame (1360x1360x1680mm)."""
import sand3d as s3d

CURB_MAT = ('rock', '#55585E')
WOOD_MAT = ('steel', '#34383F')
ROOF_MAT = ('steel', '#454A54')
WATER_MAT = ('water', '#1F4F66')


def build():
    parts = []
    with s3d.facets(20):
        curb = s3d.tube("well_curb", 1220, 880, 780)
        cap_ring = s3d.at(s3d.tube("well_coping", 1300, 860, 80), z=780)
        water = s3d.at(s3d.cylinder("well_water", 870, 420), z=60)
        parts.extend([s3d.material(curb, *CURB_MAT), s3d.material(cap_ring, *CURB_MAT), s3d.material(water, *WATER_MAT)])
    # Twin support posts + windlass roller + rope and hanging bucket
    for i, sx in enumerate((-1, 1)):
        post = s3d.at(s3d.box("well_post_%d" % i, 110, 110, 840), x=sx * 540, z=780)
        parts.append(s3d.material(post, *WOOD_MAT))
    with s3d.facets(14):
        roller = s3d.at(s3d.cylinder("windlass_roller", 110, 1080), x=-540, z=1460, ry=90)
        crank = s3d.at(s3d.box("windlass_crank", 32, 32, 200), x=610, z=1460)
        rope = s3d.at(s3d.cylinder("well_rope", 24, 480), z=980)
        bucket = s3d.at(s3d.cone("well_bucket", 220, 240, 260), z=740)
        parts.extend([s3d.material(roller, *WOOD_MAT), s3d.material(crank, *ROOF_MAT), s3d.material(rope, *WOOD_MAT), s3d.material(bucket, *WOOD_MAT)])
    top_bar = s3d.at(s3d.box("open_crossbeam", 1240, 100, 90), z=1600)
    parts.append(s3d.material(top_bar, *WOOD_MAT))
    return s3d.assembly("well_edgeville_dungeon", *parts)
