"""Silicone-bristled muddy dog paw washer tumbler with microfiber towel (120x120x175 mm)."""
import sand3d as s3d

PLASTIC = ("plastic", "#38B6FF")
BRISTLE = ("rubber", "#F4F4F0")
TOWEL = ("fabric", "#8C949C")


def build():
    with s3d.facets(12):
        cup_outer = s3d.cylinder("washer_cup_outer", 116, 125)
        cup_cav = s3d.at(s3d.cylinder("washer_cup_cav", 96, 115), z=12)
        cup = s3d.at(s3d.material(s3d.cut(cup_outer, cup_cav), *PLASTIC), z=0)

        bristle_ring = s3d.at(s3d.material(s3d.tube("inner_bristle_ring", 94, 74, 68), *BRISTLE), z=45)

    towel = s3d.at(s3d.material(s3d.box("folded_microfiber_towel", 56, 56, 65), *TOWEL), x=12, y=12, z=110)

    return s3d.assembly("pet_dog_paw_washer_cup", cup, bristle_ring, towel)
