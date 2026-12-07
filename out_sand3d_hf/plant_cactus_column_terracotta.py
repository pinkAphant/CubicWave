"""plant_cactus_column_terracotta — tall branching desert cactus, terracotta pot.

380x340x1180mm, floor z=0. Flared 12-facet terracotta planter + rim collar
(s3d.facets(12), ceramic #B95E3E) topped with pale desert sand bed
(sand #D6C29C); chunky 8-ribbed fluted vertical cactus column (d=130mm,
domed top, leaf #4A7D49) sprouting two upturned L-bent side arms at
z=570mm and z=720mm, all seamlessly joined.
"""
import sand3d as s3d

W, D, H = 380, 340, 1180
TERRA = ("ceramic", "#B95E3E")
SAND = ("sand", "#D6C29C")
LEAF = ("leaf", "#4A7D49")

POT_H = 300


def build():
    pot_profile = s3d.poly([(150, 0), (165, POT_H - 24), (140, POT_H - 24),
                            (135, 16)])
    with s3d.facets(12):
        pot = s3d.material(s3d.revolve("terracotta_planter", pot_profile),
                           *TERRA)
        rim = s3d.material(
            s3d.at(s3d.tube("rim_collar", 340, 276, 44), z=POT_H - 44), *TERRA
        )
    sand = s3d.material(
        s3d.at(s3d.cylinder("sand_bed", 300, 40), z=POT_H - 30), *SAND
    )

    with s3d.facets(8):
        column = s3d.material(
            s3d.at(s3d.cylinder("cactus_column", 130, 820), z=290), *LEAF
        )
        dome = s3d.material(
            s3d.at(s3d.dome("cactus_dome_top", 130, 70), z=1110), *LEAF
        )
        arms = []
        for i, (az, zc) in enumerate(((1, 570), (-1, 720))):
            arms.append(s3d.material(
                s3d.at(s3d.cylinder("arm_%d_bend" % i, 95, 100),
                       x=az * 90 - 50, z=zc, ry=90), *LEAF,
            ))
            arms.append(s3d.material(
                s3d.at(s3d.cylinder("arm_%d_up" % i, 95, 150),
                       x=az * 142, z=zc), *LEAF,
            ))
            arms.append(s3d.material(
                s3d.at(s3d.dome("arm_%d_top" % i, 95, 55),
                       x=az * 142, z=zc + 190 - 49), *LEAF,
            ))

    return s3d.assembly("plant_cactus_column_terracotta", pot, rim, sand,
                        column, dome, *arms)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_cactus_column_terracotta.glb")
