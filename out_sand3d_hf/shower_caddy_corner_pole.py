"""Corner floor-to-ceiling 3-tier tension-pole shower caddy 280x280x2100mm."""
import sand3d as s3d

STEEL = ("brushed_steel", "#B2BAC0")
RUBBER = ("rubber", "#2A2E33")
PLASTIC = ("glossy_plastic", "#ECEFF0")


def build():
    with s3d.facets(8):
        pole = s3d.at(s3d.material(s3d.cylinder("tension_pole", 28, 2040), *STEEL), z=30)
        bot_pad = s3d.at(s3d.material(s3d.cylinder("bottom_pad", 70, 30), *RUBBER), z=0)
        top_pad = s3d.at(s3d.material(s3d.cylinder("top_pad", 70, 30), *RUBBER), z=2070)

    parts = [pole, bot_pad, top_pad]
    outer = [(-140, 140), (140, 140), (140, -140)]
    inner = [(-113, 130), (130, 130), (130, -113)]
    for i, z in enumerate((860, 1200, 1540)):
        basket = s3d.extrude(f"corner_basket_{i}", s3d.poly(outer), 55)
        cav = s3d.at(s3d.extrude(f"basket_cav_{i}", s3d.poly(inner), 40), z=10)
        basket = s3d.cut(basket, cav)
        s3d.material(basket, *PLASTIC)
        s3d.at(basket, z=z)
        parts.append(basket)

    return s3d.assembly("shower_caddy_corner_pole", *parts)
