"""Faceted glass pineapple candy jar with diamond-cut body and crown-leaf lid."""
import sand3d as s3d

GLASS = ("glass", "#E8F5EC")
LEAF = ("glass", "#7BC47E")


def build():
    with s3d.facets(12):
        foot = s3d.at(s3d.material(s3d.cylinder("stemmed_foot", 76, 14), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("foot_stem", 42, 24), *GLASS), z=14)
        body = s3d.at(s3d.material(s3d.cylinder("diamond_cut_body", 136, 130), *GLASS), z=38)
        neck = s3d.at(s3d.material(s3d.cylinder("jar_neck", 88, 20), *GLASS), z=168)
        lid = s3d.at(s3d.material(s3d.cylinder("lid_collar", 96, 16), *LEAF), z=188)
        crown = s3d.at(s3d.material(s3d.cone("crown_leaf_finial", 76, 20, d2=12), *LEAF), z=204)

    parts = [foot, stem, body, neck, lid, crown]
    return s3d.assembly("candy_dish_pineapple_jar", *parts)
