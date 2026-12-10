"""Rooftop industrial copper_patina parapet finial seated at z=0: verdigris copper (#499b88) and bronze (#7a5430) ornate rooftop parapet corner finial with lightning rod spire. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
STEEL = ("brushed_steel", "#9AA3AB")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("finial_base", 220, 120), *BRONZE))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 240), *COPPER), z=120))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 120, 1240, d2=16), *COPPER), z=360))
    parts.append(s3d.at(s3d.material(s3d.box("crossbar", 320, 24, 24), *STEEL), z=1180))
    return s3d.assembly("roof_cop_parapet_finial", *parts)
