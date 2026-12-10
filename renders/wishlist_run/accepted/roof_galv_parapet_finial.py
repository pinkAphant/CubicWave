"""Rooftop industrial galvanized parapet corner finial with lightning rod spire."""
import sand3d as s3d

GALV = ("brushed_steel", "#9AA2A8")
IRON = ("steel", "#363A40")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_base", 140, 40), *IRON), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("finial_stem", 48, 120), *GALV), z=40))
        parts.append(s3d.at(s3d.material(s3d.sphere("finial_orb", 110), *GALV), z=160))
        parts.append(s3d.at(s3d.material(s3d.cone("lightning_spire", 36, 320, d2=6), *IRON), z=270))
    return s3d.assembly("roof_galv_parapet_finial", *parts)
