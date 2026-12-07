"""Rusted steel-grate dogleg back-alley service staircase (1800x2200x2800mm)."""
import sand3d as s3d

PRI = ("steel", "#6E4432")
SEC = ("painted_metal", "#3A4048")
ACC = ("steel", "#F4B400")


def build():
    parts = []
    # Two-flight dogleg steel alley service stair with mid-landing
    parts.append(s3d.at(s3d.material(s3d.box("mid_land_1", 1760, 860, 90), *PRI), y=620, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("col_2", 90, 90, 1080), *ACC), x=-820, y=240))
    parts.append(s3d.at(s3d.material(s3d.box("col_3", 90, 90, 1080), *ACC), x=-820, y=1000))
    parts.append(s3d.at(s3d.material(s3d.box("col_4", 90, 90, 1080), *ACC), x=820, y=240))
    parts.append(s3d.at(s3d.material(s3d.box("col_5", 90, 90, 1080), *ACC), x=820, y=1000))
    parts.append(s3d.at(s3d.material(s3d.box("tread1_6", 780, 260, 48), *PRI), x=-440, y=-960, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("tread1_7", 780, 260, 48), *PRI), x=-440, y=-730, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("tread1_8", 780, 260, 48), *PRI), x=-440, y=-500, z=540))
    parts.append(s3d.at(s3d.material(s3d.box("tread1_9", 780, 260, 48), *PRI), x=-440, y=-270, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("tread1_10", 780, 260, 48), *PRI), x=-440, y=-40, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("tread1_11", 780, 260, 48), *PRI), x=-440, y=190, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("tread2_12", 780, 260, 48), *PRI), x=440, y=180, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("tread2_13", 780, 260, 48), *PRI), x=440, y=-50, z=1440))
    parts.append(s3d.at(s3d.material(s3d.box("tread2_14", 780, 260, 48), *PRI), x=440, y=-280, z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("tread2_15", 780, 260, 48), *PRI), x=440, y=-510, z=1800))
    parts.append(s3d.at(s3d.material(s3d.box("tread2_16", 780, 260, 48), *PRI), x=440, y=-740, z=1980))
    parts.append(s3d.at(s3d.material(s3d.box("tread2_17", 780, 260, 48), *PRI), x=440, y=-970, z=2160))
    parts.append(s3d.at(s3d.material(s3d.box("rail_back_18", 1760, 44, 44), *SEC), y=1020, z=2060))
    parts.append(s3d.at(s3d.material(s3d.box("r_post_19", 44, 44, 980), *SEC), x=-840, y=1020, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("r_post_20", 44, 44, 980), *SEC), y=1020, z=1120))
    parts.append(s3d.at(s3d.material(s3d.box("r_post_21", 44, 44, 980), *SEC), x=840, y=1020, z=1120))
    return s3d.assembly("alley_stairs_dogleg_service", *parts)
