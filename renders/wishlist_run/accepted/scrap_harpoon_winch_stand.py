"""Pedestal-mounted scrap harpoon winch launcher with leaf-spring bow rail and barbed spear."""
import sand3d as s3d

STEEL = ("steel", "#3C4044")
SPRING = ("steel", "#5C4030")
CRANK = ("brushed_steel", "#8C9298")
SPEAR = ("steel", "#70757A")

W, D, H = 740, 1180, 1120


def build():
    parts = []
    # Bolted swivel turret base at z=0
    base_plate = s3d.at(s3d.material(s3d.box("winch_base_plate", 420, 420, 40), *STEEL), z=0)
    pedestal = s3d.at(s3d.material(s3d.box("winch_pedestal", 260, 260, 320), *STEEL), z=40)
    parts.extend([base_plate, pedestal])

    # Hand-crank cable drum on side of pedestal
    with s3d.facets(12):
        drum = s3d.at(s3d.material(s3d.cylinder("cable_drum", 220, 260), *CRANK), x=-260, z=200, ry=90)
        crank_arm = s3d.at(s3d.material(s3d.box("crank_arm", 24, 24, 160), *CRANK), x=-390, z=200)
        crank_grip = s3d.at(s3d.material(s3d.box("crank_grip", 60, 40, 40), *CRANK), x=-390, z=340)
        parts.extend([drum, crank_arm, crank_grip])

    # Leaf-spring bow rail frame (z=360..1040)
    for sx in (-1, 1):
        rail_arm = s3d.at(s3d.material(s3d.box(f"bow_rail_{sx}", 44, 680, 60), *SPRING), x=sx * 180, y=120, z=420)
        strut = s3d.at(s3d.material(s3d.box(f"bow_strut_{sx}", 44, 60, 620), *SPRING), x=sx * 180, y=420, z=420)
        parts.extend([rail_arm, strut])

    crossbar = s3d.at(s3d.material(s3d.box("bow_crossbar", 440, 60, 60), *SPRING), y=420, z=960)
    parts.append(crossbar)

    # Barbed harpoon spear seated along +Y on crossbar
    with s3d.facets(14):
        shaft = s3d.at(s3d.material(s3d.cylinder("harpoon_shaft", 36, 740), *SPEAR), y=-120, z=990, rx=-90)
        barb_l = s3d.at(s3d.material(s3d.box("harpoon_barb_l", 16, 120, 16), *SPEAR), x=-24, y=540, z=982)
        barb_r = s3d.at(s3d.material(s3d.box("harpoon_barb_r", 16, 120, 16), *SPEAR), x=24, y=540, z=982)
        parts.extend([shaft, barb_l, barb_r])

    return s3d.assembly("scrap_harpoon_winch_stand", *parts)
