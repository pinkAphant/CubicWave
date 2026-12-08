import sand3d as s3d

WIDTH = 148
HEIGHT = 142
GLASS = ("glass", "#EAF5FA")


def build():
    with s3d.facets(8):
        base = s3d.material(s3d.cylinder("octagonal_stepped_base_ring", 136, 14), *GLASS)
        body_profile = [(0, 0), (58, 0), (68, 10), (74, 25), (74, 94), (68, 102), (58, 102), (62, 92), (62, 28), (54, 18), (0, 18)]
        body = s3d.at(s3d.material(s3d.revolve("chamfered_octagonal_open_crystal_body", s3d.poly(body_profile)), *GLASS), z=14)
        lid_profile = [(0, 0), (70, 0), (74, 6), (68, 14), (45, 20), (18, 24), (14, 28), (0, 26)]
        lid = s3d.at(s3d.material(s3d.revolve("octagonal_pointed_pyramid_knob_lid", s3d.poly(lid_profile)), *GLASS), z=116)
    return s3d.assembly("candy_dish_octagonal_bonbon", base, body, lid)
