"""Chunky faceted marshmallow oval chill capybara squishy plushie (240x240x290mm)."""
import sand3d as s3d

COCOA = ("velvet", "#A67A52")
ESPRESSO = ("velvet", "#5E422C")
BLACK = ("plastic", "#1B1D20")
ORANGE = ("velvet", "#F08329")
LEAF = ("leaf", "#4F8A46")


def build():
    with s3d.facets(12):
        body = s3d.at(s3d.material(s3d.cylinder("capy_body", 240, 190), *COCOA), x=0, y=0, z=0)
        head_dome = s3d.at(s3d.material(s3d.dome("capy_head_dome", 236, 90), *COCOA), x=0, y=0, z=155)
        orange = s3d.at(s3d.material(s3d.sphere("tangerine_citrus", 62), *ORANGE), x=0, y=0, z=220)

    snout = s3d.at(s3d.material(s3d.chamfer(s3d.box("espresso_snout", 120, 56, 76), 10), *ESPRESSO), x=0, y=-92, z=110)
    ear_l = s3d.at(s3d.material(s3d.box("folded_ear_l", 34, 34, 38), *ESPRESSO), x=-86, y=10, z=190)
    ear_r = s3d.at(s3d.material(s3d.box("folded_ear_r", 34, 34, 38), *ESPRESSO), x=86, y=10, z=190)
    eye_l = s3d.at(s3d.material(s3d.box("sleepy_eye_l", 28, 20, 10), *BLACK), x=-46, y=-88, z=196)
    eye_r = s3d.at(s3d.material(s3d.box("sleepy_eye_r", 28, 20, 10), *BLACK), x=46, y=-88, z=196)
    leaf = s3d.at(s3d.material(s3d.box("citrus_leaf", 26, 12, 18), *LEAF), x=12, y=0, z=268, ry=25)

    return s3d.assembly(
        "plush_squish_capybara",
        body,
        head_dome,
        snout,
        ear_l,
        ear_r,
        eye_l,
        eye_r,
        orange,
        leaf,
    )
