"""Rooftop industrial neon_cyber parapet finial seated at z=0: dark charcoal (#1e2026) and amber warning (#ff7b00) ornate rooftop parapet corner finial with lightning rod spire. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#1E2026")
AMBER = ("light", "#FF7B00")
STEEL = ("brushed_steel", "#B8C0C8")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("parapet_base", 220, 120), *CHARCOAL))
        parts.append(s3d.at(s3d.material(s3d.cylinder("parapet_collar", 160, 80), *AMBER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("parapet_spire", 120, 1100, d2=16), *CHARCOAL), z=200))
        parts.append(s3d.at(s3d.material(s3d.sphere("parapet_orb", 90), *AMBER), z=1300))
        parts.append(s3d.at(s3d.material(s3d.cylinder("lightning_rod", 24, 300), *STEEL), z=1390))
    return s3d.assembly("roof_cyb_parapet_finial", *parts)
