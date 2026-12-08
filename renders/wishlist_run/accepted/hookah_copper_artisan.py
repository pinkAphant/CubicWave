"""Hand-hammered copper hookah with fluted glass vase and walnut hose."""
import sand3d as s3d

COPPER = ("copper", "#C07642")
GLASS = ("glass", "#D4EEF4")
WALNUT = ("walnut", "#6A482E")
CLAY = ("ceramic", "#8C4230")


def build():
    parts = []
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("copper_foot", 230, 24), *COPPER), z=0))
        parts.append(s3d.at(s3d.material(s3d.cone("fluted_vase", 110, 220, d2=210), *GLASS), z=24))
        parts.append(s3d.at(s3d.material(s3d.cylinder("vase_collar", 120, 24), *COPPER), z=244))
        parts.append(s3d.at(s3d.material(s3d.cone("copper_stem", 48, 280, d2=36), *COPPER), z=268))
        parts.append(s3d.at(s3d.material(s3d.cylinder("scalloped_tray", 230, 16), *COPPER), z=420))
        parts.append(s3d.at(s3d.material(s3d.cone("clay_bowl", 48, 72, d2=96), *CLAY), z=548))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bowl_crown", 104, 16), *COPPER), z=620))
        parts.append(s3d.at(s3d.material(s3d.cylinder("hose_walnut_handle", 28, 120), *WALNUT), x=100, z=300))
    return s3d.assembly("hookah_copper_artisan", *parts)
