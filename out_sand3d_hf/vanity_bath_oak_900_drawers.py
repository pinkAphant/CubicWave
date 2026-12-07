"""Warm oak 900 mm vanity with twin doors, two drawers, recessed basin and brass faucet."""
import sand3d as s3d

OAK = ("oak", "#A57848")
MARBLE = ("marble", "#ECE9E2")
CERAMIC = ("ceramic", "#F4F5F6")
BRASS = ("brass", "#CCA03D")
W, D, H = 920, 500, 940
LEG_H = 110
COUNTER_Z = 810


def build():
    parts = []
    for x in (-400, 400):
        for y in (-190, 190):
            parts.append(s3d.at(s3d.material(s3d.box(
                f"oak_leg_{x}_{y}", 60, 60, LEG_H), *OAK), x=x, y=y, z=0))

    left = s3d.at(s3d.material(s3d.box("under_sink_carcass", 600, 460, 700), *OAK),
                  x=-150, y=20, z=LEG_H)
    s3d.cut(left, s3d.at(s3d.box("sink_bay_cutter", 560, 440, 650),
                         x=-150, y=10, z=140))
    right = s3d.at(s3d.material(s3d.box("drawer_carcass", 280, 460, 700), *OAK),
                   x=310, y=24, z=LEG_H)
    for name, z in (("bottom", 130), ("top", 450)):
        s3d.cut(right, s3d.at(s3d.box(f"{name}_drawer_cavity", 244, 440, 290),
                              x=310, y=10, z=z))
    parts.extend((left, right))

    def door(name, x):
        panel = s3d.at(s3d.material(s3d.box(f"{name}_panel", 282, 24, 650), *OAK),
                       x=x, y=-222, z=140)
        pull = s3d.at(s3d.material(s3d.cylinder(f"{name}_brass_knob", 22, 16), *BRASS),
                      x=x + (105 if x < -150 else -105), y=-234, z=440, rx=90)
        leaf = s3d.group(name, panel, pull)
        s3d.joint(name, leaf, on=s3d.bbox(left, "-X-Z" if name == "door_l" else "+X-Z"),
                  kind="revolute", axis="-Z" if name == "door_l" else "Z", range=(0, 100))
        return leaf

    def drawer(name, z):
        front = s3d.at(s3d.material(s3d.box(f"{name}_front", 256, 24, 290), *OAK),
                       x=310, y=-222, z=z)
        tray = s3d.at(s3d.material(s3d.box(f"{name}_tray", 240, 420, 280), *OAK),
                      x=310, y=0, z=z + 5)
        s3d.shell(tray, 14, open="+Z")
        pull = s3d.at(s3d.material(s3d.box(f"{name}_pull", 110, 16, 18), *BRASS),
                      x=310, y=-242, z=z + 136)
        leaf = s3d.group(name, front, tray, pull)
        s3d.joint(name, leaf, on=s3d.bbox(right, "-Y+Z" if name == "drawer_top" else "-Y-Z"),
                  kind="prismatic", axis="-Y", range=(0, 320))
        return leaf

    top = s3d.at(s3d.material(s3d.box("marble_countertop", W, D, 40), *MARBLE), z=COUNTER_Z)
    s3d.cut(top, s3d.at(s3d.extrude("counter_basin_opening", s3d.ellipse(408, 318), 60),
                        x=-150, y=-15, z=800))
    parts.append(top)
    bowl = s3d.at(s3d.material(s3d.extrude("recessed_ceramic_bowl", s3d.ellipse(440, 350), 126), *CERAMIC),
                  x=-150, y=-15, z=720)
    s3d.cut(bowl, s3d.at(s3d.extrude("ceramic_basin_cavity", s3d.ellipse(400, 310), 120),
                         x=-150, y=-15, z=740))
    parts.append(bowl)

    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("faucet_base", 52, 24), *BRASS),
                            x=-150, y=185, z=850))
        parts.append(s3d.material(s3d.wire("tall_brass_faucet", [
            (-150, 185, 874), (-150, 185, 929), (-150, 80, 929), (-150, 45, 900)], 22), *BRASS))
    return s3d.assembly("vanity_bath_oak_900_drawers", *parts,
                        door("door_l", -292), door("door_r", -8),
                        drawer("drawer_bottom", 130), drawer("drawer_top", 450))
