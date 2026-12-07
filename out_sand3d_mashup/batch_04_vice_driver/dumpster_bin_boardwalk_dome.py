"""Domed-lid turquoise boardwalk steel litter receptacle (620x620x1140mm)."""
import sand3d as s3d

BODY = ("painted_metal", "#48C4C8")
LID = ("plastic", "#264653")
ACC = ("painted_metal", "#FFE45E")
STEEL = ("steel", "#262A30")
RUBBER = ("rubber", "#16191E")


def build():
    parts = []
    # Street/boardwalk litter receptacle with side drop chute
    parts.append(s3d.material(s3d.cylinder("base_1", 580, 60), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.cylinder("drum_2", 560, 760), *BODY), z=60))
    parts.append(s3d.at(s3d.material(s3d.dome("lid_dome_3", 580, 300), *LID), z=820))
    parts.append(s3d.at(s3d.material(s3d.box("chute_open_4", 280, 120, 180), *STEEL), y=-260, z=880))
    return s3d.assembly("dumpster_bin_boardwalk_dome", *parts)
