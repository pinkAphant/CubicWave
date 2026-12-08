"""Crumbling Brick Dungeon Well 1180x1180x1160 mm seated at z=0: circular rock curb with moss patches, oak winch beam, and hanging bucket."""
import sand3d as s3d

ROCK = ("rock", "#727678")
MOSS = ("moss", "#467838")
OAK = ("oak", "#644026")
IRON = ("steel", "#3E4248")
WATER = ("water", "#2A5A60")


def build():
    parts = []
    with s3d.facets(10):
        curb = s3d.tube("well_curb", 1040, 720, 620)
        parts.append(s3d.material(curb, *ROCK))
        water = s3d.at(s3d.cylinder("well_water", 724, 220), z=60)
        parts.append(s3d.material(water, *WATER))
        for i, (mx, my) in enumerate(((420, 120), (-380, 260), (60, -430))):
            moss = s3d.at(s3d.box("moss_patch_%d" % i, 180, 120, 30), x=mx, y=my, z=600)
            parts.append(s3d.material(moss, *MOSS))
    # oak winch beam on two stone posts
    for i, sx in enumerate((-1, 1)):
        post = s3d.at(s3d.box("winch_post_%d" % i, 110, 110, 540), x=sx * 430, z=620)
        parts.append(s3d.material(post, *OAK))
    beam = s3d.at(s3d.box("winch_beam", 980, 90, 90), z=1070)
    parts.append(s3d.material(beam, *OAK))
    with s3d.facets(8):
        rope = s3d.at(s3d.cylinder("winch_rope", 24, 300), z=770)
        parts.append(s3d.material(rope, *OAK))
        bucket = s3d.at(s3d.cone("well_bucket", 200, 220, d2=260), z=550)
        parts.append(s3d.material(bucket, *OAK))
    return s3d.assembly("crypt_crumbling_well_head", *parts)
