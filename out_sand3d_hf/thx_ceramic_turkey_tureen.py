"""Heirloom ceramic turkey soup tureen with lift-off back lid."""
import sand3d as s3d

WIDTH, DEPTH, HEIGHT = 280, 240, 260
BROWN = ("ceramic", "#A66838")
CREAM = ("ceramic", "#FAF7F2")


def build():
    with s3d.facets(8):
        profile = s3d.poly([(0, 0), (85, 0), (125, 55), (120, 125), (95, 155), (82, 155), (106, 120), (110, 60), (75, 18), (0, 18)])
        body = s3d.at(s3d.material(s3d.revolve("turkey_soup_cavity_body", profile), *BROWN), z=0)
        lid = s3d.at(s3d.material(s3d.dome("lift_off_upper_back_lid", 205, 68), *BROWN), z=151)
        knob = s3d.at(s3d.material(s3d.sphere("lid_knob", 28), *CREAM), z=215)
        lid_group = s3d.group("lid_lift_group", lid, knob)
        s3d.joint("lid_lift", lid_group, on=s3d.bbox(body, "+Z"), kind="prismatic", axis="Z", range=(0, 90))
        tail = []
        for i, angle in enumerate([-50, -25, 0, 25, 50]):
            feather = s3d.at(s3d.material(s3d.box(f"fan_tail_feather_{i+1}", 38, 18, 118), *BROWN), y=93, z=105, rx=-12, rz=angle)
            tail.append(feather)
        ladle = s3d.at(s3d.material(s3d.wire("notched_ceramic_ladle", [(105, -35, 50), (138, -48, 100), (145, -55, 225)], 14), *CREAM))
        cup = s3d.at(s3d.material(s3d.sphere("ladle_cup", 42), *CREAM), x=105, y=-35, z=35)
    return s3d.assembly("thx_ceramic_turkey_tureen", body, lid_group, *tail, ladle, cup)
