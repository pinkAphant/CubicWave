"""Upright rectangular 9V battery with copper shoulder and snap terminals."""
import sand3d as s3d

WIDTH = 26
DEPTH = 17
HEIGHT = 48
JACKET_H = 30
SHOULDER_H = 8

JACKET = ("painted_metal", "#26282E")
COPPER = ("copper", "#C97836")
CHROME = ("chrome", "#D6DCE2")


def build():
    jacket = s3d.at(s3d.material(s3d.box("battery_jacket", WIDTH, DEPTH, JACKET_H), *JACKET), z=0)
    shoulder = s3d.at(s3d.material(s3d.box("copper_top_shoulder", WIDTH, DEPTH, SHOULDER_H), *COPPER), z=30)
    with s3d.facets(8):
        positive = s3d.at(s3d.material(s3d.cylinder("positive_snap_terminal", 8, 10), *CHROME), x=-6, z=38)
        negative = s3d.at(s3d.material(s3d.cylinder("negative_snap_terminal", 10, 10), *CHROME), x=6, z=38)
    return s3d.assembly("battery_9v_block", jacket, shoulder, positive, negative)
