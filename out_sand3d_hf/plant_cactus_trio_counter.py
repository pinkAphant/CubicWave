"""plant_cactus_trio_counter — trio of mini potted cacti on a walnut tray.

340x140x210mm, base z=0. Chamfered rectangular walnut tray (340x140x18mm,
walnut #5D3C23) holding three 10-facet mini terracotta pots (d~108mm h=80mm,
ceramic #BC6140, sand #D6C39E soil): left ribbed barrel cactus ball with tiny
yellow flower nub, center twin-paddle prickly pear, right slender ribbed
column cactus.
"""
import sand3d as s3d

W, D, H = 340, 140, 210
WALNUT = ("walnut", "#5D3C23")
TERRA = ("ceramic", "#BC6140")
SAND = ("sand", "#D6C39E")
LEAF = ("leaf", "#4A8046")
FLOWER = ("light", "#F5D547")

TRAY_H = 18
POT_H = 80


def build():
    tray = s3d.material(
        s3d.chamfer(s3d.box("walnut_tray", W, D, TRAY_H), 6), *WALNUT
    )

    pot_profile = s3d.poly([(52, 0), (54, POT_H), (38, POT_H), (42, 12)])
    pots = []
    xs = (-105, 0, 105)
    for i, x in enumerate(xs):
        with s3d.facets(10):
            pots.append(s3d.material(
                s3d.at(s3d.revolve("pot_%d" % i, pot_profile), x=x, z=TRAY_H),
                *TERRA,
            ))
        with s3d.facets(8):
            pots.append(s3d.material(
                s3d.at(s3d.cylinder("soil_%d" % i, 76, 22), x=x, z=62), *SAND
            ))

    # left: ribbed barrel cactus ball + yellow flower nub
    with s3d.facets(10):
        barrel = s3d.material(
            s3d.at(s3d.sphere("barrel_cactus", 78), x=xs[0], z=70), *LEAF
        )
    with s3d.facets(6):
        flower = s3d.material(
            s3d.at(s3d.sphere("flower_nub", 22), x=xs[0], z=144), *FLOWER
        )

    # center: twin-paddle prickly pear
    with s3d.facets(10):
        pad1 = s3d.material(
            s3d.at(s3d.cylinder("pear_pad_1", 64, 16), x=xs[1] - 6,
                   z=110, rx=90), *LEAF
        )
        pad2 = s3d.material(
            s3d.at(s3d.cylinder("pear_pad_2", 52, 14), x=xs[1] + 16,
                   z=154, rx=90, y=-7), *LEAF
        )

    # right: slender ribbed column cactus
    with s3d.facets(10):
        column = s3d.material(
            s3d.at(s3d.cylinder("column_cactus", 44, 114), x=xs[2], z=70),
            *LEAF
        )
        col_top = s3d.material(
            s3d.at(s3d.dome("column_cactus_top", 44, 26), x=xs[2], z=184),
            *LEAF
        )

    return s3d.assembly("plant_cactus_trio_counter", tray, *pots,
                        barrel, flower, pad1, pad2, column, col_top)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_cactus_trio_counter.glb")
