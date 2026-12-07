"""Timber-slatted municipal park litter bin (620x620x1040 mm).

Octagonal dark painted-metal base ring and three hoop bands wrapping 16 vertical
chamfered oak slats around a recessed steel liner drum, topped by four struts and a
10-facet flared dark-green rain hood dome with open 360-degree drop gaps.
"""
import math

import sand3d as s3d

W = D = 620
H = 1040

DARK = ("painted_metal", "#2E3438")
GREEN = ("painted_metal", "#2F5D3A")
OAK = ("oak", "#A9773F")
LINER = ("steel", "#3A3F44")


def build():
    base = s3d.extrude("base_ring", s3d.polygon(8, 620), 60)
    base = s3d.cut(base, s3d.extrude("base_void", s3d.polygon(8, 420), 60))
    base = s3d.at(s3d.material(base, *DARK), z=0)

    with s3d.facets(8):
        liner = s3d.at(s3d.material(s3d.cylinder("liner_drum", 440, 704), *LINER), z=56)

    parts = [base, liner]

    for k in range(16):
        a = math.radians(k * 22.5)
        slat = s3d.box("oak_slat", 34, 60, 800)
        slat = s3d.at(s3d.material(slat, *OAK),
                      x=265 * math.cos(a), y=265 * math.sin(a), z=60, rz=k * 22.5)
        parts.append(slat)

    for i, zb in enumerate((200, 470, 740)):
        with s3d.facets(8):
            hoop = s3d.tube(f"hoop_band_{i}", 606, 560, 26)
        parts.append(s3d.at(s3d.material(hoop, *DARK), z=zb))

    with s3d.facets(8):
        neck = s3d.tube("hood_neck_ring", 560, 480, 112)
    parts.append(s3d.at(s3d.material(neck, *DARK), z=752))

    with s3d.facets(8):
        hood = s3d.cone("rain_hood", 620, 180, d2=340)
        hood = s3d.cut(hood, s3d.at(s3d.cone("hood_void", 576, 180, d2=296), z=0))
        hood = s3d.at(s3d.material(hood, *GREEN), z=860)
    parts.append(hood)

    return s3d.assembly("trash_bin_park_slatted", *parts)
