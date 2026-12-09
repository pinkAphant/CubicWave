"""Wheeled carnival-horror steam calliope seated at z=0 (880x480x1260mm)."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#7A1E24")
STEEL = ("steel", "#2A2E34")
BRASS = ("brass", "#D4A23E")
IVORY = ("painted_metal", "#E8E2D0")


def build():
    parts = []
    with s3d.facets(10):
        for i, (wx, sy) in enumerate(((-360, -1), (360, -1), (-360, 1), (360, 1))):
            wh = s3d.at(s3d.material(s3d.cylinder("spoked_wheel_%d" % i, 240, 40), *STEEL), x=wx, y=sy * 220, z=120, rx=90)
            parts.append(wh)
    parts.append(s3d.at(s3d.material(s3d.box("wagon_cart", 880, 480, 560), *CRIMSON), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("keyboard_deck", 760, 160, 60), *IVORY), y=-260, z=620))
    with s3d.facets(8):
        for i in range(6):
            parts.append(s3d.at(s3d.material(s3d.cylinder("whistle_pipe_%d" % i, 44, 580), *BRASS), x=-250 + i * 100, y=120, z=680))
    parts.append(s3d.at(s3d.material(s3d.box("whistle_bank", 620, 120, 120), *BRASS), y=120, z=1140))
    return s3d.assembly("sd_haunted_pipe_organ_mini_portable_calliope", *parts)
