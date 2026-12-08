"""Dragonbone Totem Staff with curved bone ribs and ember stone."""
import sand3d as s3d

SHAFT_MAT = ('steel', '#32363E')
GRIP_MAT = ('leather', '#5A3420')
BONE_MAT = ('ceramic', '#E2D6BE')
EMBER_MAT = ('light', '#FF5828')


def build():
    parts = []
    with s3d.facets(8):
        # Heavy steel core shaft seated at z=0
        base_collar = s3d.at(s3d.material(s3d.cylinder("staff_base_collar", 64, 48), *SHAFT_MAT), z=0)
        shaft = s3d.at(s3d.material(s3d.cylinder("dragonbone_shaft", 36, 1620), *SHAFT_MAT), z=48)
        grip = s3d.at(s3d.material(s3d.cylinder("leather_grip", 46, 320), *GRIP_MAT), z=760)
        parts.extend([base_collar, shaft, grip])

        # Crowned with curved bone ribs and glowing ember stone
        crown_base = s3d.at(s3d.material(s3d.cone("crown_base", 44, 80, d2=110), *BONE_MAT), z=1668)
        ember_stone = s3d.at(s3d.material(s3d.sphere("ember_stone", 96), *EMBER_MAT), z=1744)
        parts.extend([crown_base, ember_stone])

        # 4 curved bone ribs rising to z=1840
        for i in range(4):
            rib = s3d.at(
                s3d.material(s3d.box(f"bone_rib_{i}", 22, 22, 140), *BONE_MAT),
                x=0,
                y=48,
                z=1700,
                rx=-14,
                rz=i * 90,
            )
            parts.append(rib)

    return s3d.assembly("wizard_staff_dragonbone_totem", *parts)
