"""Eave-mounted LED icicle curtain light bar with 14 staggered glass drops."""
import sand3d as s3d

RAIL_W = 1600
RAIL_D = 65
RAIL_H = 32
DROP_H = 508
DROP_D = 26

RAIL_MAT = ('plastic', '#f4f4f4')
DROP_MAT = ('glass', '#e0f2fe')
LED_MAT = ('light', '#bae6fd')


def build():
    parts = []
    # Horizontal gutter mounting rail at z=0..32
    rail = s3d.at(s3d.material(s3d.box('gutter_rail', RAIL_W, RAIL_D, RAIL_H), *RAIL_MAT), z=0)
    parts.append(rail)

    # 14 staggered hanging faceted glass icicle drops (d=26, h=508)
    with s3d.facets(8):
        for i in range(14):
            dx = -715 + i * 110
            dz = DROP_H - 32
            drop = s3d.at(s3d.material(s3d.cone(f'icicle_drop_{i}', DROP_D, dz, d2=4), *DROP_MAT), x=dx, z=32)
            parts.append(drop)

    # Cold-white LED emitter strip seated on top of rail at z=32..44
    led_strip = s3d.at(s3d.material(s3d.box('led_strip', RAIL_W - 40, 24, 12), *LED_MAT), z=RAIL_H)
    parts.append(led_strip)

    return s3d.assembly('xmas_icicle_light_curtain_bar', *parts)
