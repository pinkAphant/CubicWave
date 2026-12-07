"""Mid-leap stretched blunt-faceted pond frog soaring forward, airborne (160x290x130mm)."""
import sand3d as s3d

MOSS = ("moss", "#4E7A34")
LEAF = ("leaf", "#6A9A3E")
GOLD = ("glossy_plastic", "#D8B83A")
EYE = ("glossy_plastic", "#181818")


def build():
    parts = []
    with s3d.facets(8):
        body = s3d.at(s3d.material(s3d.cylinder("streamlined_torso", 105, 150), *MOSS), y=-45, z=52.5, rx=-90)
        head = s3d.at(s3d.material(s3d.box("thrust_head", 70, 70, 30), *MOSS), y=105, z=100)
        jaw = s3d.at(s3d.material(s3d.wedge("wide_jaw", 60, 30, 14), *LEAF), x=-30, y=112, z=92, rx=-90)
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"dome_eye_{sx}", 20, 16), *GOLD), x=sx * 30, y=120, z=110))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pupil_{sx}", 12, 10), *EYE), x=sx * 30, y=126, z=112))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"front_arm_{sx}", 16, 39), *LEAF), x=sx * 20, y=70, z=45, rx=-90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hind_leg_{sx}", 22, 120), *MOSS), x=sx * 45, y=-30, z=40, rx=90))
            parts.append(s3d.at(s3d.material(s3d.wedge(f"webbed_flipper_{sx}", 70, 48, 12), *LEAF), x=sx * 45, y=-138, z=35, rx=90))
    parts += [body, head, jaw]
    return s3d.assembly("wild_pond_frog_leaping", *parts)
