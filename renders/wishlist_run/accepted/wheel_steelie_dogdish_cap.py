"""Vintage steelie wheel with dog-dish hubcap seated at z=0 (220x660x660 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#1E2024")
RIM = ("painted_metal", "#383C42")
CAP = ("chrome", "#CFD6DC")


def build():
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.tube("tire", 660, 420, 220), *TIRE), z=330, rx=90)
        rim = s3d.at(s3d.material(s3d.tube("steel_rim", 420, 340, 200), *RIM), z=330, rx=90)
        dish = s3d.at(s3d.material(s3d.cone("dogdish_cap", 340, 60, 220), *CAP), z=330, rx=90)
    return s3d.assembly("wheel_steelie_dogdish_cap", tire, rim, dish)
