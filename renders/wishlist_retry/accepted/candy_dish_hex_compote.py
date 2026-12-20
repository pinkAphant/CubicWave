"""Open hexagonal cut-glass compote dish with flared star-cut rim, tapered stem, and heavy stepped foot."""
import sand3d as s3d

GLASS = ("glass", "#EEF7FA")


def build():
    with s3d.facets(6):
        foot = s3d.at(s3d.material(s3d.cylinder("stepped_foot", 104, 24), *GLASS), z=0)
        rim = s3d.at(s3d.material(s3d.cylinder("star_cut_rim", 172, 14), *GLASS), z=120)
        cavity = s3d.at(s3d.cylinder("rim_cavity", 144, 14), z=120)
        rim = s3d.cut(rim, cavity)

        bowl = s3d.at(s3d.material(s3d.cone("compote_bowl", 48, 86, d2=144), *GLASS), z=34)
        bowl_cav = s3d.at(s3d.cone("bowl_cavity", 28, 68, d2=124), z=52)
        bowl = s3d.cut(bowl, bowl_cav)

        stem = s3d.at(s3d.material(s3d.cone("tapered_stem", 24, 96, d2=48), *GLASS), z=24)

    return s3d.assembly("candy_dish_hex_compote", foot, stem, bowl, rim)
