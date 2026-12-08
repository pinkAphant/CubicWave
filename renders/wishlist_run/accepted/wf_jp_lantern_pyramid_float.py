"""Kanto-style glowing lantern-pyramid float seated at z=0: wheeled frame raising a towering bamboo grid hung with 24 glowing chochin lanterns."""
import sand3d as s3d

W, D, H = 2400, 1200, 2650
WOOD = ("walnut", "#5E3A20")
BAMBOO = ("pine", "#C8A84E")
GLOW = ("light", "#ffaa33")
IRON = ("steel", "#3A3F45")


def _b(name, w, d, h, mat, x=0, y=0, z=0, rx=0, ry=0, rz=0):
    return s3d.at(s3d.material(s3d.box(name, w, d, h), *mat),
                  x=x, y=y, z=z, rx=rx, ry=ry, rz=rz)


def build():
    parts = []
    with s3d.facets(8):
        for i, (wx, wy) in enumerate(((-1000, -450), (1000, -450), (-1000, 450), (1000, 450))):
            parts.append(s3d.at(s3d.material(s3d.cylinder("wheel_%d" % i, 300, 90), *IRON),
                                x=wx, y=wy, z=150, rx=90))
    parts.append(_b("chassis", W, D, 120, WOOD, z=150))
    parts.append(_b("deck", W - 120, D - 120, 60, WOOD, z=270))

    # four corner posts + two cross beams
    for i, (px, py) in enumerate(((-1080, -520), (1080, -520), (-1080, 520), (1080, 520))):
        parts.append(_b("post_%d" % i, 90, 90, 2200, BAMBOO, x=px, y=py, z=330))
    parts.append(_b("beam_front", W - 180, 80, 80, BAMBOO, y=-520, z=2490))
    parts.append(_b("beam_back", W - 180, 80, 80, BAMBOO, y=520, z=2490))

    # hanging bamboo lattice grid on the front face
    for i in range(5):
        parts.append(_b("lattice_v_%d" % i, 40, 40, 1900, BAMBOO,
                        x=-880 + i * 440, y=-560, z=330))
    for i in range(4):
        parts.append(_b("lattice_h_%d" % i, W - 200, 40, 40, BAMBOO,
                        y=-560, z=600 + i * 500))

    # 24 glowing chochin lanterns: 6 columns x 4 tiers on the lattice
    with s3d.facets(6):
        for c in range(6):
            for t in range(4):
                parts.append(s3d.at(
                    s3d.material(s3d.cylinder("chochin_%d_%d" % (c, t), 150, 200), *GLOW),
                    x=-880 + c * 352, y=-620, z=430 + t * 500))

    # stepped pyramid crown
    parts.append(_b("crown_1", 1500, 750, 120, WOOD, z=2530))
    parts.append(_b("crown_2", 900, 450, 100, WOOD, z=2650 - 100))
    return s3d.assembly("wf_jp_lantern_pyramid_float", *parts)
