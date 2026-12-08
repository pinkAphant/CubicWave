"""scrap_fort_perimeter_corner — 1600x1600x2300 mm L-shaped scrap-fort corner turret wall.

90-degree intersecting rusted steel (#684028) armored plates, a raised pine (#8a6d4a)
firing step, and angled olive painted_metal (#546046) upper crenellation shields.
"""
import sand3d as s3d

STEEL = ("steel", "#684028")
PINE = ("pine", "#8A6D4A")
OLIVE = ("painted_metal", "#546046")

W, D, H = 1600, 1600, 2300


def build():
    parts = []
    # L-shaped armored base plates (90-degree intersecting)
    plate_a = s3d.material(s3d.box("armor_plate_x", 1600, 220, 1500), *STEEL)
    plate_b = s3d.material(s3d.box("armor_plate_y", 220, 1380, 1500), *STEEL)
    parts += [plate_a, plate_b]

    # Raised pine firing step at the corner
    step = s3d.material(s3d.box("corner_firing_step", 520, 520, 320), *PINE)
    step = s3d.at(step, x=-520, y=-520, z=0)
    parts.append(step)

    # Angled upper crenellation shields along both arms
    for i, sx in enumerate((-560, 0, 560)):
        shield = s3d.material(s3d.box(f"crenel_shield_x_{i}", 420, 60, 800), *OLIVE)
        shield = s3d.at(shield, x=sx, y=-140, z=1500, rx=-12)
        parts.append(shield)
    for i, sy in enumerate((120, 640)):
        shield = s3d.material(s3d.box(f"crenel_shield_y_{i}", 60, 420, 800), *OLIVE)
        shield = s3d.at(shield, x=-140, y=sy, z=1500, ry=12)
        parts.append(shield)

    return s3d.assembly("scrap_fort_perimeter_corner", *parts)
