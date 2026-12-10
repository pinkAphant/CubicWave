"""Rooftop industrial brass_heritage weathervane cupola seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) rooftop cupola turret topped with directional N/S/E/W arms and arrow weathervane. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#b88f38")
IRON = ("steel", "#2b2d30")
COPPER = ("copper", "#9c5a38")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("cupola_base", 900, 120), *BRASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 680), *BRASS), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 760, 420, d2=80), *COPPER), z=800))
        parts.append(s3d.at(s3d.material(s3d.sphere("cupola_finial", 120), *BRASS), z=1220))
    # Directional N/S/E/W arms + arrow weathervane
    parts.append(s3d.at(s3d.material(s3d.box("vane_post", 44, 44, 420), *IRON), z=1330))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 44, 620, 36), *IRON), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 620, 44, 36), *IRON), z=1620))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 520, 24, 120), *IRON), x=120, z=1730))
    return s3d.assembly("roof_brs_weathervane_cupola", *parts)
