"""Loading-dock concrete stairs with safety-yellow nosing strips (1500x2100x1720mm)."""
import sand3d as s3d

PRI = ("concrete", "#9AA0A6")
SEC = ("painted_metal", "#F4C400")
ACC = ("steel", "#2B3038")


def build():
    parts = []
    # Solid stepped masonry/concrete stair block with landing and handrails
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_1", 1400, 290, 180), *PRI), y=-840))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_nose_2", 1360, 44, 18), *SEC), y=-958, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_3", 1400, 290, 360), *PRI), y=-560))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_nose_4", 1360, 44, 18), *SEC), y=-678, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_5", 1400, 290, 540), *PRI), y=-280))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_nose_6", 1360, 44, 18), *SEC), y=-398, z=540))
    parts.append(s3d.material(s3d.box("step_blk_7", 1400, 290, 720), *PRI))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_nose_8", 1360, 44, 18), *SEC), y=-118, z=720))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_9", 1400, 290, 900), *PRI), y=280))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_nose_10", 1360, 44, 18), *SEC), y=162, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_11", 1400, 290, 1080), *PRI), y=560))
    parts.append(s3d.at(s3d.material(s3d.box("yellow_nose_12", 1360, 44, 18), *SEC), y=442, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("landing_13", 1400, 760, 1080), *PRI), y=1080))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_low_14", 44, 920), *SEC), x=-630, y=-840, z=180))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_hi_15", 44, 920), *SEC), x=-630, y=1360, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("handrail_16", 44, 1960, 44), *SEC), x=-630, y=20, z=1380, rx=31))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_low_17", 44, 920), *SEC), x=630, y=-840, z=180))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_hi_18", 44, 920), *SEC), x=630, y=1360, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("handrail_19", 44, 1960, 44), *SEC), x=630, y=20, z=1380, rx=31))
    return s3d.assembly("alley_stairs_loading_dock", *parts)
