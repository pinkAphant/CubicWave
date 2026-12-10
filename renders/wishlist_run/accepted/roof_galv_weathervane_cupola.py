"""Rooftop industrial galvanized weathervane cupola seated at z=0."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_flange", 900, 60), *GALV), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("turret_drum", 620, 620), *GALV), z=60))
        parts.append(s3d.at(s3d.material(s3d.cone("copper_cap", 760, 420, d2=60), *IRON), z=680))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spire_rod", 40, 750), *IRON), z=1100))
    # Directional N/S/E/W arms and arrow weathervane at top
    parts.append(s3d.at(s3d.material(s3d.box("cross_arm_ns", 40, 900, 40), *IRON), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("cross_arm_ew", 900, 40, 40), *IRON), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_shaft", 620, 24, 24), *IRON), x=120, z=1800))
    parts.append(s3d.at(s3d.material(s3d.wedge("arrow_head", 140, 120, 120), *IRON), x=430, z=1730))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_tail", 160, 12, 160), *IRON), x=-220, z=1732))
    return s3d.assembly("roof_galv_weathervane_cupola", *parts)
