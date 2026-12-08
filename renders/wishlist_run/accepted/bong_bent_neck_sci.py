"""Ergonomic bent-neck `glass` (#d8eef4) scientific water pipe seated at z=0 with wide puck base, internal showerhead perc, and tilted mouthpiece."""
import sand3d as s3d

GLASS = ("glass", "#d8eef4")
WATER = ("water", "#7fd4e8")
PERC = ("glass", "#e8f6fa")


def build():
    with s3d.facets(12):
        base = s3d.at(s3d.material(s3d.cylinder("puck_base", 132, 24), *GLASS), z=0)
        chamber = s3d.at(s3d.material(s3d.cylinder("chamber", 96, 150), *GLASS), z=24)
        water = s3d.at(s3d.material(s3d.cylinder("water_fill", 84, 64), *WATER), z=28)
        neck = s3d.at(s3d.material(s3d.cylinder("bent_neck", 44, 146), *GLASS), x=18, z=174, ry=18)
        mouth = s3d.at(s3d.material(s3d.tube("mouthpiece", 44, 28, 64), *GLASS), x=62, z=256, ry=18)
        perc = s3d.at(s3d.material(s3d.cylinder("showerhead_perc", 68, 12), *PERC), z=110)
    return s3d.assembly("bong_bent_neck_sci", base, chamber, water, neck, mouth, perc)
