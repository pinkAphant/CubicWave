"""Pyrography woodburning station with dual pens and basswood plaque."""
import sand3d as s3d

DARK_METAL = ("painted_metal", "#23262C")
RUBBER = ("rubber", "#1E2024")
BRASS = ("brass", "#D9AC3C")
PINE = ("pine", "#D9B378")

W, D, H = 220, 170, 110


def build():
    parts = []
    # Control box seated at z=0
    ctrl_box = s3d.at(s3d.material(s3d.box("pyrography_control_box", 110, 110, 48), *DARK_METAL), x=-55, z=0)
    parts.append(ctrl_box)
    with s3d.facets(8):
        for i, dx in enumerate((-28, 0, 28)):
            knob = s3d.at(s3d.material(s3d.cylinder(f"heat_knob_{i}", 20, 14), *BRASS), x=-55 + dx, y=-20, z=48)
            parts.append(knob)
        # Basswood plaque standing upright on cradle
        cradle = s3d.at(s3d.material(s3d.box("plaque_cradle", 96, 44, 16), *RUBBER), x=52, y=20, z=0)
        plaque = s3d.at(s3d.material(s3d.box("basswood_plaque", 96, 16, 94), *PINE), x=52, y=20, z=16)
        parts.extend([cradle, plaque])
        # Dual pens resting across front
        for i, px in enumerate((-40, 10)):
            pen = s3d.at(s3d.material(s3d.cylinder(f"cork_grip_pen_{i}", 16, 110), *RUBBER), x=px, y=-68, z=12, ry=90)
            tip = s3d.at(s3d.material(s3d.cone(f"brass_wire_tip_{i}", 12, 22, d2=4), *BRASS), x=px + 110, y=-68, z=12, ry=90)
            parts.extend([pen, tip])
    return s3d.assembly("hobby_woodburning_pyrography_kit", *parts)
