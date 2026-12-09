"""Rust C12 carbon skin fridge seated at z=0: woven carbon fiber (#1e2024) and anodized red (#d92b2b) armored industrial refrigerator with heavy latch handle, vents, and freezer door. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("steel", "#34383E")
CHROME = ("chrome", "#C6CDD4")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("plinth", 750, 750, 80), *STEEL))
    parts.append(s3d.at(s3d.material(s3d.box("carbon_body", 750, 750, 1770), *CARBON), z=80))
    parts.append(s3d.at(s3d.material(s3d.box("main_door", 670, 30, 1080), *RED), y=-385, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("freezer_door", 670, 30, 520), *RED), y=-385, z=1260))
    parts.append(s3d.at(s3d.material(s3d.box("latch_handle", 40, 40, 260), *CHROME), x=260, y=-405, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 520, 20, 180), *STEEL), y=-385, z=180))
    return s3d.assembly("c12_carbon_fridge", *parts)
