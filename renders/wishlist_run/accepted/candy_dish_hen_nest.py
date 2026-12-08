"""Vintage milk-glass hen-on-nest covered candy dish with woven basket."""
import sand3d as s3d

CERAMIC = ("ceramic", "#E8E6DF")
GOLD = ("brass", "#D8A84E")
CORAL = ("ceramic", "#D85A4A")


def build():
    with s3d.facets(12):
        # Woven basket lower bowl (hollowed ceramic)
        basket_outer = s3d.cone("nest_bowl_outer", 118, 68, d2=174)
        basket_cut = s3d.at(s3d.cone("nest_bowl_cut", 96, 62, d2=152), z=10)
        basket = s3d.at(s3d.material(s3d.cut(basket_outer, basket_cut), *CERAMIC), z=0)

        # Milk-glass dome lid seated on basket rim
        lid_dome = s3d.at(s3d.material(s3d.dome("glass_lid_dome", 168, 56), *CERAMIC), z=68)

        # Sculpted sitting hen lid finial
        hen_body = s3d.at(s3d.material(s3d.sphere("hen_body", 76), *CERAMIC), z=112)
        hen_head = s3d.at(s3d.material(s3d.sphere("hen_head", 42), *CERAMIC), x=24, z=156)
        hen_beak = s3d.at(s3d.material(s3d.cone("hen_beak", 16, 18, d2=4), *GOLD), x=44, z=172, ry=90)
        hen_tail = s3d.at(s3d.material(s3d.cone("hen_tail", 36, 42, d2=10), *CERAMIC), x=-34, z=132, ry=-45)
        hen_comb = s3d.at(s3d.material(s3d.box("hen_comb", 22, 12, 14), *CORAL), x=22, z=190)

    return s3d.assembly(
        "candy_dish_hen_nest",
        basket,
        lid_dome,
        hen_body,
        hen_head,
        hen_beak,
        hen_tail,
        hen_comb,
    )
