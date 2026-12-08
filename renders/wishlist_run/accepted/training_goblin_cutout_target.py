"""Painted Goblin Cutout Target 680x460x1380 mm seated at z=0: pine easel base holding a jagged painted_metal goblin silhouette with red bullseye chest."""
import sand3d as s3d

PINE = ("pine", "#9A7044")
GOBLIN = ("painted_metal", "#3C8838")
RED = ("painted_metal", "#C82E28")


def build():
    parts = []
    # Pine easel base seated at z=0
    for sx in (-280, 280):
        parts.append(s3d.at(s3d.material(s3d.box(f"easel_foot_{sx}", 60, 460, 40), *PINE), x=sx, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("easel_post", 60, 60, 1340), *PINE), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("easel_crossbar", 680, 40, 60), *PINE), z=900))

    # Jagged goblin silhouette (680 wide)
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.box("gob_torso", 260, 36, 420), *GOBLIN), z=520))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gob_head", 220, 36), *GOBLIN), y=18, z=940, rx=90))
        parts.append(s3d.at(s3d.material(s3d.wedge("gob_ear_l", 120, 36, 160), *GOBLIN), x=-170, z=1020, rz=90))
        parts.append(s3d.at(s3d.material(s3d.wedge("gob_ear_r", 120, 36, 160), *GOBLIN), x=170, z=1020, rz=-90))
        parts.append(s3d.at(s3d.material(s3d.box("gob_arm_l", 90, 36, 300), *GOBLIN), x=-195, z=680, ry=-20))
        parts.append(s3d.at(s3d.material(s3d.box("gob_arm_r", 90, 36, 300), *GOBLIN), x=195, z=680, ry=20))
        parts.append(s3d.at(s3d.material(s3d.box("gob_leg_l", 90, 36, 520), *GOBLIN), x=-70, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("gob_leg_r", 90, 36, 520), *GOBLIN), x=70, z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bullseye", 140, 20), *RED), y=-18, z=730, rx=90))
    return s3d.assembly("training_goblin_cutout_target", *parts)
