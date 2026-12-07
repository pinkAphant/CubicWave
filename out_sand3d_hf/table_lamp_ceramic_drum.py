"""Glazed ceramic table lamp with fabric drum shade 320x320x560mm.

Base z=0. Faceted amphora ceramic base (d_max=200, h=310, facets 6,
ceramic #3A6B78) on a 16mm brass foot ring; brass harp neck z=310..356;
warm glowing bulb (d=80) rising into the shade; tapered fabric lampshade
(d_bot=320, d_top=240, h=220) at z=340..560, fabric #F2ECE0.
"""
import sand3d as s3d

CERAMIC = ("ceramic", "#3A6B78")
BRASS = ("brass", "#CFA03C")
LIGHT = ("light", "#FFE2A6")
FABRIC = ("fabric", "#F2ECE0")


def build():
    parts = []
    # 16mm brass foot ring
    with s3d.facets(12):
        parts.append(s3d.material(
            s3d.at(s3d.tube("foot_ring", 180, 148, 16), z=0), *BRASS))
    # faceted amphora/gourd ceramic base d_max=200, z=16..326
    profile = [(0, 0), (100, 0), (96, 90), (55, 180), (68, 294), (0, 310)]
    with s3d.facets(6):
        parts.append(s3d.material(
            s3d.at(s3d.revolve("ceramic_base", s3d.poly(profile)), z=16),
            *CERAMIC))
    # brass harp neck z=310..356 (embeds into ceramic top)
    with s3d.facets(8):
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("harp_neck", 24, 46), z=310), *BRASS))
    # warm glowing bulb d=80, z=305..365 (bridges neck and shade)
    with s3d.facets(6):
        parts.append(s3d.material(
            s3d.at(s3d.sphere("glow_bulb", 80), z=305), *LIGHT))
    # tapered fabric drum shade d_bot=320 d_top=240, z=340..560
    parts.append(s3d.material(
        s3d.at(s3d.cone("drum_shade", 320, 220, d2=240), z=340), *FABRIC))
    return s3d.assembly("table_lamp_ceramic_drum", *parts)
