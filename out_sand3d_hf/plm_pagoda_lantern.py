"""Carved stone and plum-lacquered garden pagoda lantern with hollowed firebox chamber and lotus finial."""
import sand3d as s3d

ROCK = ("rock", "#6D7078")
PLUM = ("painted_metal", "#572149")
WARM_LIGHT = ("light", "#FFCA68")
BRASS = ("brass", "#CFA24C")


def build():
    parts = []
    with s3d.facets(8):
        # Wide stepped stone base seated at z=0
        base_1 = s3d.at(s3d.material(s3d.cylinder("pagoda_base_0", 460, 56), *ROCK), z=0)
        base_2 = s3d.at(s3d.material(s3d.cylinder("pagoda_base_1", 340, 48), *ROCK), z=56)
        pillar = s3d.at(s3d.material(s3d.cylinder("pagoda_pillar", 140, 320), *ROCK), z=104)
        platform = s3d.at(s3d.material(s3d.cylinder("firebox_platform", 320, 44), *PLUM), z=424)
        parts.extend([base_1, base_2, pillar, platform])

        # Hollowed hexagonal firebox chamber (open-frame <= 0.58 fill)
        box_z = 468
        box_h = 200
        # 4 corner posts + glowing amber light core inside
        for i, (px, py) in enumerate([(-85, -85), (85, -85), (-85, 85), (85, 85)]):
            post = s3d.at(s3d.material(s3d.box(f"lantern_post_{i}", 34, 34, box_h), *ROCK), x=px, y=py, z=box_z)
            parts.append(post)

        core_lamp = s3d.at(s3d.material(s3d.cylinder("lantern_flame_core", 96, 140), *WARM_LIGHT), z=box_z)
        parts.append(core_lamp)

        # Sweeping plum-lacquered pagoda roof eaves & stone lotus finial
        roof_z = box_z + box_h
        eave_1 = s3d.at(s3d.material(s3d.cone("pagoda_roof_lower", 480, 96, d2=220), *PLUM), z=roof_z)
        eave_2 = s3d.at(s3d.material(s3d.cone("pagoda_roof_upper", 250, 74, d2=96), *ROCK), z=roof_z + 96)
        finial_ring = s3d.at(s3d.material(s3d.cylinder("lotus_collar", 110, 26), *BRASS), z=roof_z + 170)
        finial_bud = s3d.at(s3d.material(s3d.dome("lotus_bud_finial", 84, 72), *PLUM), z=roof_z + 196)
        parts.extend([eave_1, eave_2, finial_ring, finial_bud])

    return s3d.assembly("plm_pagoda_lantern", *parts)
