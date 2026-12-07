"""Scandinavian oak tripod floor lamp with linen drum shade (560x560x1580 mm)."""
import math as m
import sand3d as s3d

OAK = ("oak", "#B18453")
BRASS = ("brass", "#C99D3E")
LINEN = ("fabric", "#EFE9DC")
BULB = ("light", "#FFE2A8")

HUB_Z = 1220
SPREAD = 250
LEG_LEN = 1234
LEG_RX = 11.7


def build():
    parts = []
    # Three splayed oak legs (tilted boxes, rotated to 120-degree headings)
    for i in range(3):
        a = m.radians(90 + i * 120)
        bx = int(-SPREAD * m.sin(m.radians(i * 120)))
        by = int(SPREAD * m.cos(m.radians(i * 120)))
        leg = s3d.material(s3d.box("oak_leg_%d" % i, 34, 34, LEG_LEN), *OAK)
        leg = s3d.at(leg, x=bx, y=by, z=12, rx=LEG_RX, rz=i * 120)
        parts.append(leg)
        with s3d.facets(8):
            pad = s3d.material(s3d.cylinder("foot_pad_%d" % i, 60, 12), *OAK)
        pad = s3d.at(pad, x=bx, y=by, z=0)
        parts.append(pad)
    # Brass collar hub and central socket stem
    with s3d.facets(8):
        hub = s3d.at(s3d.material(s3d.cylinder("brass_collar_hub", 90, 70), *BRASS), z=HUB_Z - 35)
        stem = s3d.at(s3d.material(s3d.cylinder("socket_stem", 40, 200), *BRASS), z=HUB_Z)
    parts += [hub, stem]
    # Glowing bulb
    with s3d.facets(6):
        bulb = s3d.material(s3d.sphere("warm_bulb", 80), *BULB)
    bulb = s3d.at(bulb, z=1380)
    parts.append(bulb)
    # Wide cylindrical linen drum shade d_out=560 d_in=540 h=320 at z=1260..1580
    with s3d.facets(12):
        shade = s3d.material(s3d.tube("linen_drum_shade", 560, 540, 320), *LINEN)
    shade = s3d.at(shade, z=1260)
    parts.append(shade)
    # Three shade support spokes from hub into the shade rim
    for i in range(3):
        a = m.radians(30 + i * 120)
        sx = int(275 * m.cos(a))
        sy = int(275 * m.sin(a))
        with s3d.facets(6):
            spoke = s3d.material(s3d.wire(
                "shade_spoke_%d" % i,
                [(0, 0, HUB_Z + 20), (sx, sy, 1280)], 12, tip="flat", rings=2), *BRASS)
        parts.append(spoke)
    return s3d.assembly("floor_lamp_tripod_oak", *parts)
