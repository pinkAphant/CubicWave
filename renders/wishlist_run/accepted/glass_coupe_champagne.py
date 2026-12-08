"""Wide shallow glass champagne coupe seated at z=0 on slender stem with sparkling wine."""
import sand3d as s3d

GLASS = ("glass", "#e2f4f8")
WINE = ("water", "#f4dc88")


def build():
    with s3d.facets(12):
        foot = s3d.at(s3d.material(s3d.cone("coupe_foot", 96, 12, d2=24), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("coupe_stem", 12, 76), *GLASS), z=12)
        bowl = s3d.at(s3d.material(s3d.cone("coupe_bowl", 24, 70, d2=98), *GLASS), z=88)
        wine = s3d.at(s3d.material(s3d.cone("sparkling_wine", 32, 42, d2=82), *WINE), z=92)
    return s3d.assembly("glass_coupe_champagne", foot, stem, bowl, wine)
