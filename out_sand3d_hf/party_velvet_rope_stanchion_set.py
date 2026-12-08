import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 1600, 320, 960
POST_X = 640
POST_H = 900


def build():
    parts = []
    brass = ("brass", "#d4a843")
    with s3d.facets(8):
        for side, x in (("left", -POST_X), ("right", POST_X)):
            parts.append(s3d.at(s3d.material(s3d.dome(f"{side}_domed_foot", 320, 70), *brass), x=x, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"{side}_base_collar", 96, 45), *brass), x=x, z=70))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"{side}_post", 46, 780), *brass), x=x, z=115))
            parts.append(s3d.at(s3d.material(s3d.box(f"{side}_neck_collar", 72, 72, 25), *brass), x=x, z=895))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"{side}_ball_finial", 80), *brass), x=x, z=880))
        rope_points = []
        for i in range(5):
            x = -600 + i * 300
            z = round(890 - 240 * (1 - (x / 600) ** 2))
            rope_points.append((x, 0, z))
        parts.append(s3d.material(s3d.wire("sagging_velvet_rope", rope_points, 34), "velvet", "#b82525"))
        for side, x in (("left", -600), ("right", 600)):
            parts.append(s3d.at(s3d.material(s3d.box(f"{side}_snap_hook", 30, 20, 50), *brass), x=x, z=860))
    return s3d.assembly("party_velvet_rope_stanchion_set", *parts)
