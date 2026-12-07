"""wild_tortoise_walking — 300x440x210 mm blunt-faceted land tortoise mid-stroll at z=0."""
import sand3d as s3d

LEATHER = ("leather", "#6B5A3E")
WALNUT = ("walnut", "#4A3421")
MOSS = ("ceramic", "#5E7A3A")
TAN = ("leather", "#B89A6E")
GLOSS = ("glossy_plastic", "#1A1A1C")


def build():
    parts = []
    leg_xy = [(-92, 102), (92, 102), (-92, -102), (92, -102)]
    lift = [0, 10, 10, 0]
    with s3d.facets(6):
        for i, ((x, y), dz) in enumerate(zip(leg_xy, lift)):
            parts.append(s3d.material(s3d.at(s3d.cylinder(f"leg_{i}", 70, 52), x=x, y=y, z=dz), *LEATHER))

    with s3d.facets(4):
        plastron = s3d.loft(
            "plastron_belly",
            s3d.at(s3d.rect(240, 312, r=52), z=38),
            s3d.at(s3d.rect(268, 340, r=58), z=66),
        )
        skirt = s3d.loft(
            "carapace_rim",
            s3d.at(s3d.rect(300, 364, r=76), z=62),
            s3d.at(s3d.rect(290, 350, r=74), z=94),
        )
        shell = s3d.loft(
            "carapace_dome",
            s3d.at(s3d.rect(280, 336, r=72), z=90),
            s3d.at(s3d.rect(224, 272, r=60), z=160),
            s3d.at(s3d.rect(112, 144, r=36), z=210),
        )
    parts.append(s3d.material(plastron, *TAN))
    parts.append(s3d.material(skirt, *MOSS))
    parts.append(s3d.material(shell, *WALNUT))

    with s3d.facets(6):
        neck = s3d.at(s3d.material(s3d.cylinder("neck", 46, 56), *LEATHER), rx=-48, y=168, z=56)
        head = s3d.at(s3d.material(s3d.sphere("head", 64), *LEATHER), y=188, z=84)
    parts += [neck, head]

    with s3d.facets(4):
        for sx, tag in ((-1, "l"), (1, "r")):
            parts.append(s3d.material(s3d.at(s3d.sphere(f"eye_{tag}", 14), x=sx * 24, y=206, z=118), *GLOSS))

    tail = s3d.at(s3d.material(s3d.wedge("tail", 42, 56, 28), *LEATHER), ry=180, y=-192, z=54)
    parts.append(tail)
    return s3d.assembly("wild_tortoise_walking", *parts)
