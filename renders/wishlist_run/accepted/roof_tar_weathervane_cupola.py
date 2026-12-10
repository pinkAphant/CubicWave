"""Rooftop industrial concrete_tar weathervane cupola seated at z=0: tarred concrete (#525457) and galvanized trim (#a8b0b6) rooftop cupola turret topped with directional N/S/E/W arms and arrow weathervane. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")
DARK = ("steel", "#2E3238")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("cupola_base", 900, 120), *TAR))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 620), *TAR), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_crown", 760, 90), *GALV), z=740))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 820, 420, d2=60), *GALV), z=830))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 44, 600), *DARK), z=1250))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 32, 900, 32), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 900, 32, 32), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 620, 24, 120), *DARK), x=180, z=1730))
    return s3d.assembly("roof_tar_weathervane_cupola", *parts)
