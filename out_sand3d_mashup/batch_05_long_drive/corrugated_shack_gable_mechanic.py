"""Gable-roof corrugated roadside mechanic shanty with wide double doors and window (2900x2600x2850 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#92989E")
RUST = ("steel", "#75442A")
BLUE_DOOR = ("painted_metal", "#38566E")
PINE = ("pine", "#886A48")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("floor_slab", 2760, 2480, 60), *PINE))
    parts.append(s3d.at(s3d.material(s3d.box("wall_l", 36, 2440, 2150), *GALV), x=-1360, z=60))
    # Right wall with window cutout
    wr = s3d.at(s3d.material(s3d.box("wall_r", 36, 2440, 2150), *RUST), x=1360, z=60)
    parts.append(s3d.cut(wr, s3d.at(s3d.box("win_cut", 90, 820, 620), x=1360, z=1080)))
    parts.append(s3d.at(s3d.material(s3d.box("wall_b", 2740, 36, 2150), *GALV), y=1210, z=60))
    # Front wall with wide double garage doors
    wf = s3d.at(s3d.material(s3d.box("wall_f", 2740, 36, 2150), *GALV), y=-1210, z=60)
    parts.append(s3d.cut(wf, s3d.at(s3d.box("d_cut", 1720, 90, 1940), y=-1210, z=60)))
    parts.append(s3d.at(s3d.material(s3d.box("door_l", 840, 44, 1920), *BLUE_DOOR), x=-430, y=-1228, z=60))
    parts.append(s3d.at(s3d.material(s3d.box("door_r", 840, 44, 1920), *BLUE_DOOR), x=430, y=-1228, z=60))
    # Pitched A-frame corrugated roof panels
    parts.append(s3d.at(s3d.material(s3d.box("roof_l", 1620, 2680, 32), *RUST), x=-720, z=2480, ry=-24))
    parts.append(s3d.at(s3d.material(s3d.box("roof_r", 1620, 2680, 32), *GALV), x=720, z=2480, ry=24))
    parts.append(s3d.at(s3d.material(s3d.box("ridge_cap", 160, 2700, 36), *RUST), z=2810))
    asm = s3d.assembly("corrugated_shack_gable_mechanic", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
