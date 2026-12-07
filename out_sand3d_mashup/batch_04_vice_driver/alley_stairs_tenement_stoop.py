"""Poured-concrete tenement alley stoop with twin pipe handrails (1400x1900x1680mm)."""
import sand3d as s3d

PRI = ("concrete", "#A8AEA8")
SEC = ("painted_metal", "#2B3038")
ACC = ("steel", "#D0D6DC")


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
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_low_8", 44, 920), *SEC), x=-630, y=-840, z=180))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_hi_9", 44, 920), *SEC), x=-630, y=1360, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("handrail_10", 44, 1960, 44), *SEC), x=-630, y=20, z=1380, rx=31))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_low_11", 44, 920), *SEC), x=630, y=-840, z=180))
    parts.append(s3d.at(s3d.material(s3d.cylinder("post_hi_12", 44, 920), *SEC), x=630, y=1360, z=1080))
    parts.append(s3d.at(s3d.material(s3d.box("handrail_13", 44, 1960, 44), *SEC), x=630, y=20, z=1380, rx=31))
    return s3d.assembly("alley_stairs_tenement_stoop", *parts)
