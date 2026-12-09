"""Two-piece oak cue rack seated at z=0 holding four tapered pine billiard cues."""
import sand3d as s3d

OAK = ("oak", "#8C623C")
PINE = ("pine", "#D0AA74")
CHALK = ("plastic", "#3868B8")


def build():
    parts = []
    # Two-piece oak rack: lower rail and upper rail connected by side cheeks
    lower_rail = s3d.at(s3d.material(s3d.box("rack_lower_rail", 480, 84, 24), *OAK), z=0)
    upper_rail = s3d.at(s3d.material(s3d.box("rack_upper_rail", 480, 84, 24), *OAK), z=896)
    parts.extend([lower_rail, upper_rail])

    for sx in (-228, 228):
        cheek = s3d.at(s3d.material(s3d.box(f"rack_cheek_{sx}", 24, 84, 872), *OAK), x=sx, z=24)
        parts.append(cheek)

    # Four tapered pine billiard cues with chalked tips
    with s3d.facets(8):
        for i in range(4):
            cx = -150 + i * 100
            shaft = s3d.at(s3d.material(s3d.cone(f"cue_shaft_{i}", 22, 860, d2=12), *PINE), x=cx, z=24)
            tip = s3d.at(s3d.material(s3d.cylinder(f"cue_tip_{i}", 12, 36), *CHALK), x=cx, z=884)
            parts.extend([shaft, tip])

    return s3d.assembly("pool_cue_rack_wall", *parts)
