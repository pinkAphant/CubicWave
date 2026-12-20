"""Classic `plastic` (#2c588c) twin-roller cigarette rolling machine seated at z=0 with `fabric` (#d8d2c4) vinyl apron."""
import sand3d as s3d

BLUE = ("plastic", "#2C588C")
FABRIC = ("fabric", "#D8D2C4")
CHROME = ("chrome", "#D0D6DC")


def build():
    parts = []
    # Twin-roller rolling machine seated at z=0
    parts.append(s3d.at(s3d.material(s3d.box("base_plate", 112, 34, 10), *BLUE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("apron", 104, 26, 10), *FABRIC), z=10))
    parts.append(s3d.at(s3d.material(s3d.box("roller_l", 34, 24, 18), *BLUE), x=-28, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("roller_r", 34, 24, 18), *BLUE), x=28, z=20))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("crank_arm", 8, 24), *CHROME), x=52, z=18, ry=90))
    return s3d.assembly("rolling_machine_box", *parts)
