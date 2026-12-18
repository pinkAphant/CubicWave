"""Two-piece oak cue rack seated at z=0 holding four tapered pine billiard cues."""
import sand3d as s3d

OAK = ("oak", "#8C623C")
PINE = ("pine", "#D0AA74")
CHALK = ("plastic", "#3868B8")


def build():
    parts = []
    # Two-piece oak rack: lower floor rail + upper back rail connected by side cheeks
    parts.append(s3d.at(s3d.material(s3d.box("rack_floor_rail", 480, 84, 24), *OAK), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back_rail", 480, 24, 48), *OAK), y=30, z=872))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cheek_l", 24, 84, 848), *OAK), x=-228, z=24))
    parts.append(s3d.at(s3d.material(s3d.box("rack_cheek_r", 24, 84, 848), *OAK), x=228, z=24))

    # Four tapered pine billiard cues with chalked tips
    with s3d.facets(8):
        for i in range(4):
            cx = -150 + i * 100
            shaft = s3d.material(s3d.cone(f"cue_shaft_{i}", 26, 880, d2=14), *PINE)
            parts.append(s3d.at(shaft, x=cx, y=-10, z=24))
            tip = s3d.material(s3d.cylinder(f"chalk_tip_{i}", 14, 16), *CHALK)
            parts.append(s3d.at(tip, x=cx, y=-10, z=904))

    return s3d.assembly("pool_cue_rack_wall", *parts)
