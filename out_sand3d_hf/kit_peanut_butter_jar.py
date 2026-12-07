"""kit_peanut_butter_jar — stubby pantry peanut butter jar with wrap label and chunky cap."""
import sand3d as s3d

BODY = ("plastic", "#AD733D")
LABEL = ("plastic", "#3B7EC2")
CAP = ("glossy_plastic", "#C9332D")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.cylinder("jar_body", 96, 112), z=0)
        parts.append(s3d.material(body, *BODY))
        neck = s3d.at(s3d.cone("recessed_neck", 88, 18, d2=92), z=104)
        parts.append(s3d.material(neck, *BODY))
        label = s3d.at(s3d.cylinder("sky_blue_wrap_label", 98, 48), z=30)
        parts.append(s3d.material(label, *LABEL))
        cap = s3d.at(s3d.cylinder("crimson_screw_cap", 96, 26), z=118)
        parts.append(s3d.material(cap, *CAP))
    return s3d.assembly("kit_peanut_butter_jar", *parts)
