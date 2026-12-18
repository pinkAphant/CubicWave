"""Portable cupholder-sized travel hookah seated at z=0."""
import sand3d as s3d

ALU = ("aluminium", "#3C4654")
GLASS = ("glass", "#D6EEF4")
HOSE = ("rubber", "#22252A")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.material(s3d.cylinder("glass_jar_base", 112, 110), *GLASS))
        parts.append(s3d.at(s3d.material(s3d.cylinder("aluminium_stem", 34, 110), *ALU), z=110))
        parts.append(s3d.at(s3d.material(s3d.cone("wind_cover", 56, 60, d2=24), *ALU), z=220))
        parts.append(s3d.at(s3d.material(s3d.torus("coiled_hose", 84, 14), *HOSE), x=42, z=130, ry=90))
    return s3d.assembly("hookah_travel_bottle", *parts)
