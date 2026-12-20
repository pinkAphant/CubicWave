"""Rooftop industrial neon_cyber weathervane cupola with directional arms."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#1E2026")
AMBER = ("light", "#FF7B00")
STEEL = ("brushed_steel", "#424852")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_base", 900, 120), *CHARCOAL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cupola_drum", 720, 760), *CHARCOAL), z=120))
        parts.append(s3d.at(s3d.material(s3d.cylinder("amber_lantern", 560, 280), *AMBER), z=880))
        parts.append(s3d.at(s3d.material(s3d.cone("cupola_roof", 820, 340, d2=80), *CHARCOAL), z=1160))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vane_mast", 48, 350), *STEEL), z=1500))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ns", 24, 620, 24), *STEEL), z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("vane_cross_ew", 620, 24, 24), *STEEL), z=1720))
    parts.append(s3d.at(s3d.material(s3d.box("vane_arrow", 260, 16, 120), *AMBER), x=220, z=1730))
    return s3d.assembly("roof_cyb_weathervane_cupola", *parts)
