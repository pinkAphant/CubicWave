"""Plump moss-green blunt-faceted pond frog seated on haunches at z=0 (150x170x115mm)."""
import sand3d as s3d

MOSS = ("moss", "#4E7A34")
LEAF = ("leaf", "#6A9A3E")
BELLY = ("glossy_plastic", "#E8E0C0")
GOLD = ("glossy_plastic", "#D8B83A")
EYE = ("glossy_plastic", "#181818")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.cone("squat_body", 140, 75, d2=100), *MOSS), y=-10, z=24)
        jaw = s3d.at(s3d.material(s3d.wedge("smiling_jaw", 96, 42, 26), *LEAF), y=69, z=76)
        belly = s3d.at(s3d.material(s3d.box("cream_belly", 70, 18, 58), *BELLY), y=58, z=49)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.wedge(f"hind_haunch_{sx}", 48, 70, 52), *MOSS), x=sx * 51, y=-20, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"webbed_foot_{sx}", 44, 48, 12), *LEAF), x=sx * 50, y=25, z=2))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"front_leg_{sx}", 20, 48), *LEAF), x=sx * 30, y=54, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"gold_eye_{sx}", 26, 16), *GOLD), x=sx * 26, y=-2, z=99))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pupil_{sx}", 10, 8), *EYE), x=sx * 26, y=8, z=103))
    parts += [body, jaw, belly]
    return s3d.assembly("wild_pond_frog_sitting", *parts)
