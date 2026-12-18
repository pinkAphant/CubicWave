"""Ceramic breakfast plate with 5 pancakes, butter pat, and syrup pitcher."""
import sand3d as s3d

PLATE = ("ceramic", "#F6F4EC")
PANCAKE = ("oak", "#C68642")
BUTTER = ("plastic", "#FFDF5A")
SYRUP = ("glass", "#E6F4FA")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("breakfast_plate", 220, 14), *PLATE), z=0))
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pancake_{i}", 160, 18), *PANCAKE), z=14 + i * 18))
    parts.append(s3d.at(s3d.material(s3d.box("butter_pat", 28, 28, 14), *BUTTER), x=-12, y=12, z=104))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("syrup_pitcher", 64, 96), *SYRUP), x=138, y=0, z=14))
    return s3d.assembly("food_pancake_stack_butter_syrup", *parts)
