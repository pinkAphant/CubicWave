"""Rooftop industrial copper_patina weathervane cupola seated at z=0: verdigris copper (#499b88) and bronze (#7a5430) rooftop cupola turret topped with directional N/S/E/W arms and arrow weathervane. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
DARK = ("steel", "#2E3238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("cupola_base", 900, 120), *BRONZE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 560, 620), *COPPER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 760, 420, d2=60), *COPPER), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("spire_rod", 48, 690), *DARK), z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("compass_bar_ns", 420, 48, 48), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("compass_bar_ew", 48, 420, 48), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("arrow_shaft", 620, 32, 32), *BRONZE), z=1810))
    parts.append(s3d.at(s3d.material(s3d.wedge("arrow_head", 140, 120, 120), *BRONZE), x=310, z=1730))
    return s3d.assembly("roof_cop_weathervane_cupola", *parts)
