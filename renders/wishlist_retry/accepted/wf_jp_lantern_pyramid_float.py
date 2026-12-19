"""Kanto-style glowing lantern-pyramid float seated at z=0: wheeled frame raising a towering bamboo grid hung with 24 glowing chochin lanterns."""
import sand3d as s3d

W, D, H = 2400, 1200, 2650
WOOD = ("walnut", "#5E3A20")
BAMBOO = ("pine", "#C8A84E")
GLOW = ("light", "#FFAA33")
IRON = ("steel", "#3A3F45")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    parts = []
    # wheeled frame: 4 iron wheels + chassis rails
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-1050, -450), (1050, -450), (-1050, 450), (1050, 450))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("iron_wheel_%d" % i, 300, 90), *IRON),
                                x=wx, y=wy, z=150, rx=90))
    parts.append(_b("chassis_rail_f", W, 80, 80, WOOD, y=-520, z=220))
    parts.append(_b("chassis_rail_b", W, 80, 80, WOOD, y=520, z=220))
    parts.append(_b("chassis_cross_f", 80, D, 80, WOOD, x=-1000, z=220))
    parts.append(_b("chassis_cross_b", 80, D, 80, WOOD, x=1000, z=220))

    # four corner posts rising to the crown
    for i, (px, py) in enumerate(((-1050, -450), (1050, -450), (-1050, 450), (1050, 450))):
        parts.append(_b("corner_post_%d" % i, 90, 90, 2200, WOOD, x=px, y=py, z=300))

    # towering bamboo grid: 3 tiers of horizontal rails
    for t, rz in enumerate((700, 1250, 1800)):
        parts.append(_b("grid_rail_f_%d" % t, W - 200, 60, 60, BAMBOO, y=-450, z=rz))
        parts.append(_b("grid_rail_b_%d" % t, W - 200, 60, 60, BAMBOO, y=450, z=rz))
        parts.append(_b("grid_rail_l_%d" % t, 60, D - 200, 60, BAMBOO, x=-1050, z=rz))
        parts.append(_b("grid_rail_r_%d" % t, 60, D - 200, 60, BAMBOO, x=1050, z=rz))

    # 24 glowing chochin lanterns hung on the grid (6 per tier)
    with s3d.facets(8):
        for t, rz in enumerate((700, 1250, 1800)):
            for i in range(6):
                lx = -800 + i * 320
                ly = -450 if i % 2 == 0 else 450
                parts.append(s3d.at(s3d.material(s3d.sphere("chochin_%d_%d" % (t, i), 170), *GLOW),
                                    x=lx, y=ly, z=rz + 60))

    # stepped pyramid crown
    parts.append(_b("crown_tier_1", 2200, 1100, 120, WOOD, z=2350))
    parts.append(_b("crown_tier_2", 1500, 750, 120, WOOD, z=2470))
    parts.append(_b("crown_finial", 200, 200, 60, GLOW, z=2590))
    return s3d.assembly("wf_jp_lantern_pyramid_float", *parts)
