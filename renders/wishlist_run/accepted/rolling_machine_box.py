"""Classic `plastic` (#2c588c) twin-roller cigarette rolling machine seated at z=0 with `fabric` (#d8d2c4) vinyl apron."""
import sand3d as s3d

PLASTIC = ("plastic", "#2C588C")
FABRIC = ("fabric", "#D8D2C4")
CHROME = ("chrome", "#D2D8E0")


def build():
    parts = []
    # Twin-roller rolling machine seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 112, 34, 10), *PLASTIC), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("apron", 104, 26, 4), *FABRIC), z=10))
    parts.append(s3d.at(s3d.material(s3d.box("roller_l", 28, 28, 14), *CHROME), x=-24, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("roller_r", 28, 28, 14), *CHROME), x=24, z=14))
    parts.append(s3d.at(s3d.material(s3d.box("crank_arm", 12, 12, 28), *PLASTIC), x=48, z=10))
    return s3d.assembly("rolling_machine_box", *parts)
