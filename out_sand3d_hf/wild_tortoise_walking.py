"""wild_tortoise_walking — 300x440x210 mm blunt-faceted land tortoise mid-stroll at z=0."""
import sand3d as s3d

LEATHER = ("leather", "#6B5A3E")
WALNUT = ("walnut", "#4A3421")
MOSS = ("moss", "#5E7A3A")
TAN = ("leather", "#B89A6E")
GLOSS = ("glossy_plastic", "#1A1A1C")


def build():
    parts = []
    # four elephantine legs, diagonal pair mid-stride
    leg_xy = [(-95, 120), (95, 120), (-95, -120), (95, -120)]
    lift = [0, 14, 14, 0]
    with s3d.facets(6):
        for i, ((x, y), dz) in enumerate(zip(leg_xy, lift)):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"leg_{i}", 78, 96), x=x, y=y, z=dz), *LEATHER))
    # flat plastron belly plate
    parts.append(s3d.material(
        s3d.at(s3d.box("plastron", 268, 380, 34), z=88), *TAN))
    # high domed 8-facet carapace with moss saddle
    with s3d.facets(6):
        skirt = s3d.at(s3d.material(
            s3d.cylinder("moss_skirt", 300, 24), *MOSS), z=116)
        shell = s3d.at(s3d.material(
            s3d.dome("carapace_dome", 298, 78), *WALNUT), z=132)
    parts += [skirt, shell]
    # thick neck column carrying the head forward
    with s3d.facets(6):
        neck = s3d.at(s3d.material(
            s3d.cylinder("neck", 46, 82), *LEATHER), y=180, z=110)
    # blunt head + beak jaw
    with s3d.facets(6):
        head = s3d.at(s3d.material(
            s3d.sphere("head", 62), *LEATHER), y=200, z=148)
        beak = s3d.at(s3d.material(
            s3d.cone("beak", 44, 28), *LEATHER), rx=90, y=250, z=180)
    parts += [neck, head, beak]
    # dark bead eyes
    with s3d.facets(4):
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.material(
                s3d.at(s3d.sphere(f"eye_{tag}", 14), x=sx * 19, y=219, z=184), *GLOSS))
    # stubby tail wedge behind
    tail = s3d.at(s3d.material(
        s3d.wedge("tail", 46, 60, 34), *LEATHER), ry=180, y=-150, z=96)
    parts.append(tail)
    return s3d.assembly("wild_tortoise_walking", *parts)
