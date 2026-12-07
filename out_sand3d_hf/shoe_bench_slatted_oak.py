"""Slatted oak entryway shoe bench with two open shoe racks 1040x360x480mm.

Front at -Y, floor z=0. Four oak end posts (46x46x448) support a chamfered
oak seat plank (1040x360x32 at z=448..480) and two lower slatted shoe tiers
(6 longitudinal 38x18 slats at z=110 and z=275; clear shoe heights ~155mm).
"""
import sand3d as s3d

OAK = ("oak", "#A67948")


def build():
    parts = []
    # four sturdy oak end posts 46x46x448
    for i, (px, py) in enumerate(((-497, -157), (497, -157),
                                  (-497, 157), (497, 157))):
        parts.append(s3d.material(
            s3d.at(s3d.box("end_post_%d" % i, 46, 46, 448), x=px, y=py, z=0),
            *OAK))
    # solid chamfered oak seat plank 1040x360x32 at z=448..480
    parts.append(s3d.material(
        s3d.chamfer(s3d.at(s3d.box("seat_plank", 1040, 360, 32), z=448), 6),
        *OAK))
    # two lower slatted shoe tiers: 6 longitudinal slats each, resting on
    # end support blocks that embed into the posts
    for tier, (tier_z, sup_z) in enumerate(((110, 90), (275, 255))):
        for j, sx in enumerate((-480, 480)):
            parts.append(s3d.material(
                s3d.at(s3d.box("tier_support_%d_%d" % (tier, j), 30, 314, 20),
                       x=sx, z=sup_z), *OAK))
        for j in range(6):
            sy = -117.5 + j * 47
            parts.append(s3d.material(
                s3d.at(s3d.box("shoe_slat_%d_%d" % (tier, j), 968, 40, 18),
                       y=sy, z=tier_z), *OAK))
    return s3d.assembly("shoe_bench_slatted_oak", *parts)
