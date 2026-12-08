"""Classic steel-and-oak garden wheelbarrow with pneumatic tire (1380x640x660 mm)."""
import sand3d as s3d

GREEN = ("painted_metal", "#1F5E3B")
OAK = ("oak", "#9C6B3B")
RUBBER = ("rubber", "#1E2024")
STEEL = ("steel", "#34383E")


def build():
    parts = []
    with s3d.facets(12):
        # Pneumatic front wheel seated at z=0
        parts.append(s3d.at(s3d.material(s3d.torus("pneumatic_tire", 260, 48), *RUBBER), x=-560, z=154, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_hub", 90, 70), *STEEL), x=-560, z=154, ry=90))
        # Front axle stub connecting wheel to tray frame
        parts.append(s3d.at(s3d.material(s3d.box("front_axle", 40, 220, 40), *STEEL), x=-520, z=134))
    # Flared open tray via loft
    tray_bot = s3d.at(s3d.rect(620, 340), x=-120, z=220)
    tray_top = s3d.at(s3d.rect(760, 480), x=-120, z=520)
    tray = s3d.material(s3d.loft("flared_tray", tray_bot, tray_top), *GREEN)
    parts.append(tray)
    # Long oak handles + rear legs
    for i, sy in enumerate((-1, 1)):
        parts.append(s3d.at(s3d.material(s3d.box(f"handle_{i}", 1000, 44, 44), *OAK), x=190, y=sy * 200, z=440))
        parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 44, 44, 440), *OAK), x=240, y=sy * 200, z=0))
    return s3d.assembly("cozy_garden_wheelbarrow_wood", *parts)
