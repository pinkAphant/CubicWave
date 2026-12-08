"""Woven bamboo tiki torch on deck base with flared reed basket top (220x220x1680 mm)."""
import sand3d as s3d

OAK = ("oak", "#7D5432")
BAMBOO = ("pine", "#C8A258")
COPPER = ("copper", "#B86B3A")
FLAME = ("light", "#FF8E24")


def build():
    with s3d.facets(8):
        base = s3d.at(s3d.material(s3d.cylinder("weighted_deck_stand", 220, 48), *OAK), z=0)
        pole = s3d.at(s3d.material(s3d.cylinder("bamboo_pole", 56, 1420), *BAMBOO), z=48)
        collar = s3d.at(s3d.material(s3d.cylinder("copper_fuel_canister", 110, 120), *COPPER), z=1468)
        basket = s3d.at(s3d.material(s3d.cone("woven_reed_basket", 110, 140, d2=220), *BAMBOO), z=1540)
        flame = s3d.at(s3d.material(s3d.cone("flame", 90, 100, d2=16), *FLAME), z=1580)
    return s3d.assembly("sd_tiki_torch_bamboo_pole_flame", base, pole, collar, basket, flame)
