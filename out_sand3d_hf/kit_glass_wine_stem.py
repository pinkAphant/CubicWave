"""kit_glass_wine_stem: 88 x 88 x 216 mm Chunky 12-gon stemmed wine glass."""
import sand3d as s3d

GLASS = ("glass", "#DDEFF2")


def build():
    with s3d.facets(12):
        foot = s3d.at(s3d.material(s3d.cylinder("wine_foot", 80, 12), *GLASS), z=0)
        stem = s3d.at(s3d.material(s3d.cylinder("wine_stem", 16, 96), *GLASS), z=12)
        bowl = s3d.at(s3d.material(s3d.cone("wine_bowl", 50, 108, d2=88), *GLASS), z=108)
        cavity = s3d.at(s3d.cone("wine_bowl_cavity", 30, 96, d2=68), z=120)
        bowl = s3d.cut(bowl, cavity)
    return s3d.assembly("kit_glass_wine_stem", foot, stem, bowl)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d/kit_glass_wine_stem.glb")
