"""Classic covered wishing well with windlass crank joint (1650x1650x2650 mm)."""
import sand3d as s3d

ROCK = ("rock", "#7A7268")
CONCRETE = ("concrete", "#8A8580")
WATER = ("water", "#1E4A5A")
WALNUT = ("walnut", "#5E3A20")
PINE = ("pine", "#B98A4E")
OAK = ("oak", "#8A6234")
STEEL = ("steel", "#9AA0A6")


def build():
    with s3d.facets(8):
        curb = s3d.cylinder("well_curb", 1360, 860)
        curb = s3d.cut(curb, s3d.at(s3d.cylinder("curb_bore", 1000, 640), z=240))
        curb = s3d.material(s3d.at(curb, z=0), *ROCK)
        coping = s3d.material(s3d.at(s3d.tube("coping_rim", 1440, 980, 90), z=860), *CONCRETE)
        water = s3d.material(s3d.at(s3d.cylinder("well_water", 1002, 140), z=240), *WATER)

    parts = [curb, coping, water]
    posts = []
    for px in (-560, 560):
        post = s3d.chamfer(s3d.at(s3d.box("roof_post", 120, 120, 1760), x=px, z=856), 6)
        parts.append(s3d.material(post, *WALNUT))
        posts.append(post)

    roof = s3d.join(
        s3d.at(s3d.box("roof_slab", 1650, 1000, 36), y=-424, z=1950, rx=41),
        s3d.at(s3d.box("roof_slab", 1650, 1000, 36), y=424, z=1950, rx=-41),
    )
    parts.append(s3d.material(roof, *PINE))
    ridge = s3d.at(s3d.box("roof_ridge", 1640, 110, 60), z=2590)
    parts.append(s3d.material(ridge, *WALNUT))

    with s3d.facets(12):
        roller = s3d.material(s3d.at(s3d.cylinder("windlass_roller", 90, 1330), x=-665, z=1405, ry=90), *OAK)
        rope = s3d.material(s3d.at(s3d.cylinder("bucket_rope", 12, 470), z=940), *WALNUT)
        bucket = s3d.material(s3d.at(s3d.cylinder("stave_bucket", 220, 200), z=740), *OAK)
        band = s3d.material(s3d.at(s3d.tube("bucket_band", 232, 220, 30), z=850), *STEEL)
    crank_arm = s3d.material(s3d.at(s3d.box("crank_arm", 30, 30, 150), x=630, z=1330), *STEEL)
    crank_grip = s3d.material(s3d.at(s3d.cylinder("crank_grip", 34, 120), x=630, z=1345, ry=90), *STEEL)

    windlass = s3d.group("windlass_crank", roller, crank_arm, crank_grip, rope,
                        bucket, band)
    s3d.joint("windlass_crank", windlass, on=s3d.bbox(posts[1], "+X"),
              kind="revolute", axis="X", range=(-360, 360))

    return s3d.assembly("mon_wishing_well_covered", *parts, windlass)
