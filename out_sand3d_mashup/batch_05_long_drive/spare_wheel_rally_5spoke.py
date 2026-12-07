"""Wide 16-inch rally 5-spoke alloy wheel with low-profile tire and red center cap (620x620x215 mm)."""
import sand3d as s3d

TIRE = ("rubber", "#1E2022")
ALLOY = ("aluminium", "#B8BEC4")
RED_CAP = ("painted_metal", "#B32B24")


def build():
    parts = []
    with s3d.facets(24):
        parts.append(s3d.material(s3d.tube("lowpro_tire", 620, 420, 215), *TIRE))
        parts.append(s3d.at(s3d.material(s3d.tube("alloy_barrel", 428, 392, 195), *ALLOY), z=10))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hub_core", 120, 44), *ALLOY), z=155))
        parts.append(s3d.at(s3d.material(s3d.cylinder("red_cap", 68, 16), *RED_CAP), z=195))
    # Five tapered alloy spokes
    for ang in (0, 72, 144, 216, 288):
        spoke = s3d.material(s3d.box(f"spoke_{ang}", 165, 38, 22), *ALLOY)
        parts.append(s3d.at(spoke, x=115, z=172, rz=ang))
    asm = s3d.assembly("spare_wheel_rally_5spoke", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
