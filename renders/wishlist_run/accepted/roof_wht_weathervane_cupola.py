"""Rooftop industrial clean_white weathervane cupola seated at z=0: enamel white (#e6eaee) and sky blue (#4a90c2) rooftop cupola turret topped with directional N/S/E/W arms and arrow weathervane. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
DARK = ("steel", "#2B3038")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("cupola_base", 900, 120), *WHITE))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 620, 620), *WHITE), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 760, 420, d2=60), *BLUE), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 44, 690), *DARK), z=1160))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 420, 36, 36), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 36, 420, 36), *DARK), z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 560, 24, 120), *BLUE), z=1730))
    return s3d.assembly("roof_wht_weathervane_cupola", *parts)
