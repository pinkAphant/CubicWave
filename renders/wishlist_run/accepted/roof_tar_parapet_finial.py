"""Rooftop industrial concrete_tar parapet finial seated at z=0: tarred concrete (#525457) and galvanized trim (#a8b0b6) ornate rooftop parapet corner finial with lightning rod spire. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("finial_base", 220, 120), *TAR))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_shaft", 120, 420), *TAR), z=120))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 180), *GALV), z=540))
        parts.append(s3d.at(s3d.material(s3d.cone("finial_spire", 110, 420, d2=16), *GALV), z=720))
    return s3d.assembly("roof_tar_parapet_finial", *parts)
