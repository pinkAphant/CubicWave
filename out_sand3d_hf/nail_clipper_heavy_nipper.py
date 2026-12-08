import sand3d as s3d

STEEL = ("brushed_steel", "#B6BEC6")


def build():
    left_profile = s3d.poly([(round(x * 0.8), y) for x, y in [(-3, -64), (-18, -62), (-26, -40), (-18, -5), (-9, 25), (-4, 38), (-2, 64), (-12, 58), (-13, 40), (-16, 25), (-25, -7), (-31, -39)]])
    right_profile = s3d.mirror(left_profile, flip="x")
    left = s3d.at(s3d.material(s3d.extrude("left_spring_leaf_handle_and_jaw", left_profile, 10), *STEEL), z=0)
    right = s3d.at(s3d.material(s3d.extrude("right_spring_leaf_handle_and_jaw", right_profile, 10), *STEEL), z=10)
    with s3d.facets(8):
        hinge = s3d.at(s3d.material(s3d.cylinder("nipper_hinge_rivet", 16, 20), *STEEL), y=30, z=0)
    return s3d.assembly("nail_clipper_heavy_nipper", left, right, hinge)
