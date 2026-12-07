"""Chunky dark steel harbor bollard seated at z=0: 260x260x40 base plate, 140mm octagonal post h=420, 200mm domed cap h=60."""
import sand3d as s3d

STEEL = ("steel", "#23282D")


def build():
    plate = s3d.material(s3d.box("base_plate", 260, 260, 40), *STEEL)
    post = s3d.material(s3d.at(s3d.extrude("post", s3d.polygon(8, 140), 420), z=40), *STEEL)
    cap = s3d.material(s3d.at(s3d.extrude("cap", s3d.polygon(8, 200), 60), z=460), *STEEL)
    return s3d.assembly("smoke_iron_bollard", plate, post, cap)
