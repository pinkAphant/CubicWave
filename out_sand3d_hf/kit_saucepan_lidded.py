"""kit_saucepan_lidded — brushed-steel saucepan with grip handle and domed glass lid on lid_lift."""
import sand3d as s3d

STEEL = ("brushed_steel", "#C8CDD3")
GRIP = ("plastic", "#242629")
GLASS = ("glass", "#CFE4EA")


def build():
    parts = []
    with s3d.facets(12):
        body = s3d.at(s3d.cylinder("saucepan_body", 200, 116), z=0)
        body = s3d.shell(body, 10, open="+Z")
        parts.append(s3d.material(body, *STEEL))
    with s3d.facets(8):
        rim = s3d.at(s3d.tube("rolled_steel_rim", 196, 176, 10), z=103)
        parts.append(s3d.material(rim, *STEEL))
        lid_rim = s3d.at(s3d.tube("lid_steel_rim", 204, 170, 10), z=114)
        dome = s3d.at(s3d.dome("domed_glass_lid", 184, 22), z=122)
        knob = s3d.at(s3d.cylinder("black_top_knob", 44, 24), z=142)
    handle = s3d.at(s3d.box("angled_grip_handle", 22, 170, 26), y=175, z=100)
    parts.append(s3d.material(handle, *GRIP))
    tang = s3d.at(s3d.box("handle_steel_tang", 16, 28, 24), y=100, z=94)
    parts.append(s3d.material(tang, *STEEL))
    lid = s3d.group("lid_lift_group",
                    s3d.material(lid_rim, *STEEL),
                    s3d.material(dome, *GLASS),
                    s3d.material(knob, *GRIP))
    s3d.joint("lid_lift", lid, on=s3d.bbox(body, "+Z"),
              kind="prismatic", axis="Z", range=(0, 120))
    parts.append(lid)
    return s3d.assembly("kit_saucepan_lidded", *parts)
