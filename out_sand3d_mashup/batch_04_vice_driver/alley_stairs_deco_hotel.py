"""Art-deco curved-parapet pastel hotel service steps (1600x2000x1760mm)."""
import sand3d as s3d

PRI = ("concrete", "#E6DED0")
SEC = ("painted_metal", "#48C4C8")
ACC = ("steel", "#FF5DA2")


def build():
    parts = []
    # Solid stepped masonry/concrete stair block with landing and handrails
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_1", 1560, 290, 180), *PRI), y=-840))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_2", 1560, 290, 360), *PRI), y=-560))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_3", 1560, 290, 540), *PRI), y=-280))
    parts.append(s3d.material(s3d.box("step_blk_4", 1560, 290, 720), *PRI))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_5", 1560, 290, 900), *PRI), y=280))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_6", 1560, 290, 1080), *PRI), y=560))
    parts.append(s3d.at(s3d.material(s3d.box("landing_7", 1560, 760, 1080), *PRI), y=1080))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_8", 160, 2200, 1500), *SEC), x=-870, y=80))
    parts.append(s3d.at(s3d.material(s3d.box("cap_trim_9", 180, 2240, 60), *ACC), x=-870, y=80, z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_10", 160, 2200, 1500), *SEC), x=870, y=80))
    parts.append(s3d.at(s3d.material(s3d.box("cap_trim_11", 180, 2240, 60), *ACC), x=870, y=80, z=1500))
    return s3d.assembly("alley_stairs_deco_hotel", *parts)
