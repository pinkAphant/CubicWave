"""Compact 600mm slate-blue birch vanity, hinged doors, oval sink 620x480x920mm, front -Y."""
import sand3d as s3d

BIRCH = ("birch", "#4F6375")
CERAMIC = ("ceramic", "#F4F5F6")
CHROME = ("chrome", "#CFD6DD")
STEEL = ("brushed_steel", "#AEB5BC")

W, D = 620, 480


def build():
    carcass = s3d.material(s3d.box("vanity_carcass", W, 440, 760), *BIRCH)
    interior = s3d.at(s3d.box("interior_cutter", 560, 400, 660), z=80)
    plumb_notch = s3d.at(s3d.box("plumbing_notch", 160, 120, 200), y=170, z=80)
    door_open_l = s3d.at(s3d.box("door_open_l", 266, 40, 560), x=-143, y=-200, z=430)
    door_open_r = s3d.at(s3d.box("door_open_r", 266, 40, 560), x=143, y=-200, z=430)
    s3d.cut(carcass, interior, plumb_notch, door_open_l, door_open_r)
    carcass = s3d.at(carcass, y=20, z=80)
    toe = s3d.material(s3d.at(s3d.box(
        "toe_kick", 500, 420, 80), z=0), *BIRCH)

    top = s3d.at(s3d.material(s3d.box(
        "countertop", W, D, 45), *CERAMIC), z=838)
    bowl = s3d.at(s3d.cylinder("bowl_cutter", 380, 130), z=823)
    s3d.cut(top, bowl)
    with s3d.facets(8):
        drain = s3d.at(s3d.material(s3d.cylinder(
            "sink_drain", 56, 60), *CHROME), z=828)

    with s3d.facets(8):
        f_base = s3d.at(s3d.material(s3d.cylinder(
            "faucet_base", 52, 26), *CHROME), y=205, z=871)
        f_riser = s3d.material(s3d.wire(
            "faucet_riser", [(0, 205, 893), (0, 205, 909)], 22), *CHROME)
        f_spout = s3d.material(s3d.wire(
            "faucet_spout", [(0, 205, 911), (0, 70, 898)], 18), *CHROME)
        f_knob = s3d.material(s3d.wire(
            "faucet_knob", [(-55, 205, 895), (55, 205, 895)], 14), *CHROME)

    def door(name, cx):
        panel = s3d.material(s3d.at(s3d.box(
            name + "_panel", 262, 24, 556), x=cx, y=-184, z=182), *BIRCH)
        recess = s3d.material(s3d.at(s3d.box(
            name + "_recess", 200, 8, 470), x=cx, y=-200, z=182), *BIRCH)
        pull = s3d.material(s3d.at(s3d.box(
            name + "_pull", 90, 8, 16), x=cx, y=-206, z=480), *STEEL)
        return s3d.group(name, panel, recess, pull)

    door_l = door("door_l", -143)
    door_r = door("door_r", 143)
    s3d.joint("door_l", door_l, on=s3d.bbox(carcass, "-X-Z"),
              kind="revolute", axis="-Z", range=(0, 100))
    s3d.joint("door_r", door_r, on=s3d.bbox(carcass, "+X-Z"),
              kind="revolute", axis="Z", range=(0, 100))
    return s3d.assembly("vanity_bath_single_600", carcass, toe, top, drain,
                        f_base, f_riser, f_spout, f_knob, door_l, door_r)
