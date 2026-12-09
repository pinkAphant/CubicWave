"""Rust C12 carbon skin windmill tower seated at z=0: woven carbon fiber (#1e2024) and anodized red (#d92b2b) lattice wind turbine tower with generator nacelle and three-blade rotor hub. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("steel", "#34383E")
BLADE = ("painted_metal", "#C8CCD2")

BASE_D = 1400
TOWER_H = 2000


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("tower_foot", BASE_D, 120), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("tower_mast", 420, TOWER_H, d2=220), *CARBON), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("nacelle", 260, 420), *RED), y=120, z=2120, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("rotor_hub", 180, 160), *RED), y=-280, z=2120, rx=90))
    for i in range(3):
        parts.append(s3d.at(s3d.material(s3d.box(f"blade_{i}", 140, 24, 760), *BLADE), y=-340, z=2120, ry=i * 120))
    return s3d.assembly("c12_carbon_windmill_tower", *parts)
