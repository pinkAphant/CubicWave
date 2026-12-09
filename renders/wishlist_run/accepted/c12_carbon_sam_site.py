"""Rust C12 carbon skin sam site seated at z=0: woven carbon fiber (#1e2024) and anodized red (#d92b2b) surface-to-air missile launcher with rotating pod, four launch tubes, and radar dish. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("steel", "#34383E")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("base_plate", 1200, 1200, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("pedestal", 420, 420, 620), *CARBON), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("launcher_pod", 900, 900, 760), *RED), z=700))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_1", 220, 900), *DARK), x=-220, y=-450, z=1080, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_2", 220, 900), *DARK), x=220, y=-450, z=1080, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_3", 220, 900), *DARK), x=-220, y=-450, z=1320, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tube_4", 220, 900), *DARK), x=220, y=-450, z=1320, rx=90))
    parts.append(s3d.at(s3d.material(s3d.box("radar_mast", 80, 80, 520), *STEEL), x=420, y=220, z=80))
    parts.append(s3d.at(s3d.material(s3d.box("radar_dish", 360, 60, 360), *CARBON), x=420, y=220, z=1290))
    return s3d.assembly("c12_carbon_sam_site", *parts)
