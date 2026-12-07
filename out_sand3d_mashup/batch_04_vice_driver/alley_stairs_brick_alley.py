"""Brick-walled narrow side-alley stepped passage with iron rail (1360x2400x1800mm)."""
import sand3d as s3d

PRI = ("steel", "#9C4A38")
SEC = ("concrete", "#8C9296")
ACC = ("steel", "#22262C")


def build():
    parts = []
    # Solid stepped masonry/concrete stair block with landing and handrails
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_1", 1400, 290, 180), *PRI), y=-840))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_2", 1400, 290, 360), *PRI), y=-560))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_3", 1400, 290, 540), *PRI), y=-280))
    parts.append(s3d.material(s3d.box("step_blk_4", 1400, 290, 720), *PRI))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_5", 1400, 290, 900), *PRI), y=280))
    parts.append(s3d.at(s3d.material(s3d.box("step_blk_6", 1400, 290, 1080), *PRI), y=560))
    parts.append(s3d.at(s3d.material(s3d.box("landing_7", 1400, 760, 1080), *PRI), y=1080))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_8", 160, 2200, 1500), *PRI), x=-790, y=80))
    parts.append(s3d.at(s3d.material(s3d.box("cap_trim_9", 180, 2240, 60), *ACC), x=-790, y=80, z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("parapet_10", 160, 2200, 1500), *PRI), x=790, y=80))
    parts.append(s3d.at(s3d.material(s3d.box("cap_trim_11", 180, 2240, 60), *ACC), x=790, y=80, z=1500))
    return s3d.assembly("alley_stairs_brick_alley", *parts)
