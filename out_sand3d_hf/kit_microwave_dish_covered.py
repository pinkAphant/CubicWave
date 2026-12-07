"""Covered microwave casserole dish 240x210x115 mm with liftable glass lid."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E6EFEA")
GLASS = ("glass", "#D5EBF0")


def build():
    parts = []
    with s3d.facets(6):
        # hollow ceramic bowl: outer 210 dia x 74, >=12 mm wall
        bowl = s3d.material(s3d.cylinder("ceramic_casserole_bowl", 210, 74), *CERAMIC)
        bowl = s3d.at(bowl, z=0, rz=30)
        cavity = s3d.at(s3d.cylinder("bowl_cavity", 184, 70), z=8, rz=30)
        bowl = s3d.cut(bowl, cavity)
        parts.append(bowl)
        # twin flat side grip ears -> 240 mm overall width, embedded in bowl wall
        for i, x in enumerate((-104, 104)):
            ear = s3d.material(s3d.box("side_grip_ear_%d" % i, 32, 60, 14), *CERAMIC)
            ear = s3d.at(ear, x=x, z=54)
            parts.append(ear)
        # domed glass lid with skirt embedding into the bowl rim
        skirt = s3d.material(s3d.cylinder("lid_skirt", 196, 10), *GLASS)
        skirt = s3d.at(skirt, z=69, rz=30)
        dome = s3d.material(s3d.dome("glass_vented_lid", 200, 30), *GLASS)
        dome = s3d.at(dome, z=74, rz=30)
        knob = s3d.material(s3d.cylinder("lid_top_knob", 40, 18), *GLASS)
        knob = s3d.at(knob, z=97, rz=30)
        leaf = s3d.group("lid_leaf", skirt, dome, knob)
        parts.append(leaf)
        # small vent bosses
        for i in range(3):
            vent = s3d.material(s3d.cylinder("lid_vent_%d" % i, 10, 14), *GLASS)
            vent = s3d.at(vent, x=-16 + i * 16, y=10, z=96)
            parts.append(vent)
    s3d.joint("lid_lift", leaf, on=s3d.bbox(bowl, "+Z"), kind="prismatic", axis="Z", range=(0, 100))
    return s3d.assembly("kit_microwave_dish_covered", *parts)
