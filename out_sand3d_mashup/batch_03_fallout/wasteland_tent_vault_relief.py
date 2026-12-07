"""Vault-Tec blue-and-yellow emergency surface relief tent (3000x2800x2260mm)."""
import sand3d as s3d

TARP = ("fabric", "#2E5482")
FRAME = ("painted_metal", "#D9B032")
WOOD = ("pine", "#7E6242")
STEEL = ("steel", "#34383E")
LAMP = ("light", "#FFD878")


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("floor_tarp", 3000, 2800, 40), *WOOD), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_-1380_-1280", 68, 68, 1491), *STEEL), x=-1380, y=-1280, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_-1380_1280", 68, 68, 1491), *STEEL), x=-1380, y=1280, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_1380_-1280", 68, 68, 1491), *STEEL), x=1380, y=-1280, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("corner_post_1380_1280", 68, 68, 1491), *STEEL), x=1380, y=1280, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_l", 32, 2600, 1446), *TARP), x=-1400, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("side_wall_r", 32, 2600, 1446), *TARP), x=1400, z=40))
    parts.append(s3d.at(s3d.material(s3d.box("rear_wall", 2800, 32, 1446), *TARP), y=1300, z=40))
    parts.append(s3d.at(s3d.material(s3d.wedge("gable_roof", 3120, 2920, 769, top=180), *TARP), z=1491))
    return s3d.assembly("wasteland_tent_vault_relief", *parts)
