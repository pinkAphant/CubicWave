"""Retro-futuristic Vault-style AutoDoc surgical bed with overhead gantry and robotic arms."""
import sand3d as s3d

PAINTED_METAL = ("painted_metal", "#7C8E96")
RUBBER = ("rubber", "#222426")
STEEL = ("brushed_steel", "#9EA4AA")
LIGHT = ("light", "#44DD66")

WIDTH = 1250
DEPTH = 2150
HEIGHT = 1950


def build():
    parts = []
    # Contoured exam table seated at z=0
    for sx in (-420, 420):
        for sy in (-720, 720):
            parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{sx}_{sy}", 70, 70, 620), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("exam_table_frame", WIDTH, DEPTH - 150, 120), *PAINTED_METAL), z=620))
    parts.append(s3d.at(s3d.material(s3d.box("rubber_pad", WIDTH - 60, DEPTH - 210, 110), *RUBBER), z=740))
    parts.append(s3d.at(s3d.material(s3d.box("headrest", 420, 260, 140), *RUBBER), y=780, z=850))

    # Arched overhead gantry
    for sx in (-540, 540):
        parts.append(s3d.at(s3d.material(s3d.box(f"gantry_pillar_{sx}", 90, 90, HEIGHT - 120), *STEEL), x=sx, y=200, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("gantry_arch", WIDTH, 120, 120), *STEEL), y=200, z=HEIGHT - 120))

    # Three articulated robotic scalpel/laser arms
    with s3d.facets(16):
        for i, ax in enumerate((-320, 0, 320)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arm_mount_{i}", 80, 180), *STEEL), x=ax, y=200, z=HEIGHT - 300))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"arm_link_{i}", 44, 320), *STEEL), x=ax, y=200, z=HEIGHT - 620))
            parts.append(s3d.at(s3d.material(s3d.cone(f"arm_tool_{i}", 60, 140, d2=12), *LIGHT), x=ax, y=200, z=HEIGHT - 760))

    # Monitor screen
    parts.append(s3d.at(s3d.material(s3d.box("monitor_screen", 320, 60, 240), *LIGHT), x=420, y=-680, z=920))
    return s3d.assembly("cryo_robotic_autodoc_bay", *parts)
