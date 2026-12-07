"""Vertical-axis Savonius split-drum wind turbine on tripod base 1420x1420x3200 mm."""
import sand3d as s3d

FRAME = ("steel", "#3F454C")
DRUM_A = ("painted_metal", "#8C3D28")
DRUM_B = ("painted_metal", "#4C6A78")
GEN = ("brushed_steel", "#687078")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 1100, 1100, 80), *FRAME), z=0))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("gen_housing", 460, 540), *GEN), z=80))
        parts.append(s3d.at(s3d.material(s3d.cylinder("center_shaft", 110, 2580), *FRAME), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_scoop_1", 560, 1080), *DRUM_A), x=-220, z=840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_scoop_2", 560, 1080), *DRUM_B), x=220, z=840))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_scoop_3", 560, 1080), *DRUM_B), y=-220, z=1960))
        parts.append(s3d.at(s3d.material(s3d.cylinder("drum_scoop_4", 560, 1080), *DRUM_A), y=220, z=1960))
    return s3d.assembly("turbine_savonius_drum", *parts)
