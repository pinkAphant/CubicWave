"""Park picnic table and attached benches in oak and rind-green painted metal with a carved watermelon bowl centerpiece."""
import sand3d as s3d

OAK = ("oak", "#9A6B3F")
RIND_DARK = ("painted_metal", "#1F5E2E")
RIND_LIGHT = ("painted_metal", "#7BC45A")
FLESH_RED = ("ceramic", "#E83B4E")


def build():
    parts = []
    for i, sx in enumerate([-480, 480]):
        parts.append(s3d.at(s3d.material(s3d.box(f"ground_sleeper_{i}", 64, 1320, 48), *RIND_DARK), x=sx, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_l_{i}", 56, 70, 640), *RIND_DARK), x=sx, y=-180, z=48))
        parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_r_{i}", 56, 70, 640), *RIND_DARK), x=sx, y=180, z=48))
        parts.append(s3d.at(s3d.material(s3d.box(f"table_bearer_{i}", 56, 540, 40), *RIND_DARK), x=sx, y=0, z=688))
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_post_f_{i}", 56, 70, 380), *RIND_DARK), x=sx, y=-540, z=48))
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_post_b_{i}", 56, 70, 380), *RIND_DARK), x=sx, y=540, z=48))

    for i, ty in enumerate([-210, -70, 70, 210]):
        parts.append(s3d.at(s3d.material(s3d.box(f"table_plank_{i}", 1360, 120, 44), *OAK), x=0, y=ty, z=728))

    for side, by in [("front", -540), ("back", 540)]:
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_plank_{side}", 1360, 260, 40), *RIND_LIGHT), x=0, y=by, z=428))

    with s3d.facets(12):
        bowl_outer = s3d.at(s3d.material(s3d.cylinder("melon_bowl_outer", 260, 110), *RIND_DARK), x=0, y=0, z=772)
        bowl_cut = s3d.at(s3d.cylinder("melon_bowl_cavity", 216, 92), x=0, y=0, z=790)
        parts.append(s3d.cut(bowl_outer, bowl_cut))
        rim_ring = s3d.at(s3d.material(s3d.tube("melon_bowl_flesh_rim", 242, 206, 18), *FLESH_RED), x=0, y=0, z=882)
        parts.append(rim_ring)

    return s3d.assembly("wml_picnic_table", *parts)
