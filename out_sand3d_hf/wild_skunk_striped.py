"""Chunky black-and-white double-striped blunt-faceted skunk, tail high at z=0 (220x620x390mm)."""
import sand3d as s3d

BLACK = ("velvet", "#1C1C1E")
WHITE = ("fabric", "#F0F0EC")
NOSE = ("glossy_plastic", "#0E0E10")


def build():
    parts = []
    with s3d.facets(8):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.box(f"front_paw_{sx}", 42, 50, 45), *BLACK), x=sx * 72, y=40, z=2))
            parts.append(s3d.at(s3d.material(s3d.box(f"rear_paw_{sx}", 42, 50, 45), *BLACK), x=sx * 72, y=-228, z=2))
            parts.append(s3d.at(s3d.material(s3d.box(f"ear_{sx}", 24, 12, 28), *BLACK), x=sx * 26, y=110, z=178))
            parts.append(s3d.at(s3d.material(s3d.box(f"eye_{sx}", 11, 11, 11), *NOSE), x=sx * 20, y=167, z=130))
            parts.append(s3d.at(s3d.material(s3d.box(f"dorsal_stripe_{sx}", 28, 250, 12), *WHITE), x=sx * 32, y=-30, z=164))
        body = s3d.at(s3d.material(s3d.cylinder("low_body", 220, 170), *BLACK), y=-20, z=0)
        rump = s3d.at(s3d.material(s3d.cylinder("rump", 185, 150), *BLACK), y=-255, z=93, rx=-90)
        head = s3d.at(s3d.material(s3d.cylinder("head", 116, 80), *BLACK), x=-40, y=110, z=130, ry=90)
        snout = s3d.at(s3d.material(s3d.wedge("wedge_snout", 56, 48, 40), *BLACK), y=158, z=125, rx=-90)
        nose = s3d.at(s3d.material(s3d.box("nose_tip", 14, 14, 12), *NOSE), y=201, z=125)
        forehead = s3d.at(s3d.material(s3d.box("forehead_stripe", 24, 80, 10), *WHITE), y=130, z=180)
        tail1 = s3d.at(s3d.material(s3d.cone("tail_base", 55, 130, d2=44), *BLACK), y=-250, z=170, rx=12)
        tail2 = s3d.at(s3d.material(s3d.cone("tail_mid", 48, 115, d2=38), *BLACK), y=-320, z=272, rx=-8)
        tail3 = s3d.at(s3d.material(s3d.cone("tail_crown", 52, 70, d2=26), *BLACK), y=-310, z=320)
        tailstripe = s3d.at(s3d.material(s3d.box("tail_white_stripe", 20, 90, 12), *WHITE), y=-366, z=275)
    parts += [body, rump, head, snout, nose, forehead, tail1, tail2, tail3, tailstripe]
    return s3d.assembly("wild_skunk_striped", *parts)
