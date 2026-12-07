"""Classic painted birch toy nutcracker soldier with articulated jaw_hinge."""
import sand3d as s3d

BASE_D = 114
BASE_H = 20
BOOT_H = 48
TROUSER_H = 68
BELT_H = 16
TORSO_H = 84
HEAD_H = 60
HAT_H = 84

GREEN_BASE = ("painted_metal", "#2E6A41")
BLACK_MAT = ("painted_metal", "#1F2227")
WHITE_MAT = ("birch", "#F0EDE6")
CRIMSON = ("birch", "#B8292B")
BRASS = ("brass", "#DFB24C")
BIRCH = ("birch", "#D6B07E")
BEARD_WHITE = ("fabric", "#F4F2EC")


def build():
    parts = []
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("soldier_base", BASE_D, BASE_H), *GREEN_BASE), z=0)
        parts.append(base)

    # Boots (z = 20..68)
    z = BASE_H
    for side, sx in (("left", -22), ("right", 22)):
        parts.append(s3d.at(s3d.material(s3d.box(f"boot_{side}", 32, 46, BOOT_H), *BLACK_MAT), x=sx, y=-4, z=z))

    # Trousers (z = 68..136)
    z += BOOT_H
    with s3d.facets(6):
        for side, sx in (("left", -22), ("right", 22)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"trouser_{side}", 30, TROUSER_H), *WHITE_MAT), x=sx, z=z))

    # Belt + brass buckle (z = 136..152)
    z += TROUSER_H
    parts.append(s3d.at(s3d.material(s3d.box("waist_belt", 82, 60, BELT_H), *BLACK_MAT), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("belt_buckle", 26, 12, 20), *BRASS), y=-36, z=z - 2))

    # Crimson jacket torso + brass buttons + epaulettes (z = 152..236)
    z += BELT_H
    parts.append(s3d.at(s3d.material(s3d.box("jacket_torso", 82, 58, TORSO_H), *CRIMSON), z=z))
    parts.append(s3d.at(s3d.material(s3d.box("epaulette_left", 24, 34, 14), *BRASS), x=-44, z=z + TORSO_H - 10))
    parts.append(s3d.at(s3d.material(s3d.box("epaulette_right", 24, 34, 14), *BRASS), x=44, z=z + TORSO_H - 10))

    # Arms + birch hands (total X width = 120 mm)
    for side, sx in (("left", -50), ("right", 50)):
        parts.append(s3d.at(s3d.material(s3d.box(f"arm_{side}", 20, 26, 70), *CRIMSON), x=sx, z=z + 12))
        parts.append(s3d.at(s3d.material(s3d.box(f"hand_{side}", 18, 22, 20), *BIRCH), x=sx, z=z - 8))

    # Stationary upper head (z = 236..296)
    z += TORSO_H
    head_block = s3d.at(s3d.material(s3d.box("head_block", 62, 56, HEAD_H), *BIRCH), z=z)
    parts.append(head_block)
    # Eyes, nose, mustache on front face (y = -28)
    parts.append(s3d.at(s3d.material(s3d.box("eye_left", 10, 10, 10), *BLACK_MAT), x=-14, y=-30, z=z + 38))
    parts.append(s3d.at(s3d.material(s3d.box("eye_right", 10, 10, 10), *BLACK_MAT), x=14, y=-30, z=z + 38))
    parts.append(s3d.at(s3d.material(s3d.box("nose_bridge", 12, 14, 18), *BIRCH), y=-35, z=z + 24))
    parts.append(s3d.at(s3d.material(s3d.box("mustache", 46, 12, 12), *BEARD_WHITE), y=-34, z=z + 14))

    # Articulated lower jaw + beard + rear lever on revolute joint `jaw_hinge`
    jaw_y = -20
    jaw_z = z - 4
    lower_jaw = s3d.at(s3d.material(s3d.box("lower_jaw", 40, 44, 18), *BIRCH), y=-10, z=jaw_z)
    beard = s3d.at(s3d.material(s3d.wedge("white_beard", 38, 14, 38, top=6), *BEARD_WHITE), y=-34, z=jaw_z - 22)
    rear_lever = s3d.at(s3d.material(s3d.box("rear_lever", 14, 28, 42), *BIRCH), y=42, z=jaw_z - 16)
    jaw_group = s3d.group("jaw_assembly", lower_jaw, beard, rear_lever)
    parts.append(s3d.joint("jaw_hinge", jaw_group, on=s3d.bbox(head_block, "+Y-Z"), kind="revolute", axis="X", range=(-22, 0)))

    # Tall black cylindrical shako hat (z = 296..380)
    z += HEAD_H
    with s3d.facets(8):
        hat = s3d.at(s3d.material(s3d.cylinder("shako_hat", 74, HAT_H), *BLACK_MAT), z=z)
        parts.append(hat)
    parts.append(s3d.at(s3d.material(s3d.box("hat_visor", 66, 22, 10), *BLACK_MAT), y=-40, z=z + 4))
    parts.append(s3d.at(s3d.material(s3d.box("hat_badge", 20, 10, 26), *BRASS), y=-38, z=z + 34))

    return s3d.assembly("hol_nutcracker_soldier", *parts)
