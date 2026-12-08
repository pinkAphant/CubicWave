import sand3d as s3d

W, D, H = 280, 220, 120
WOOD = ("oak", "#7a4e2d")
GOLD = ("fabric", "#d4a843")
RED = ("fabric", "#b82525")


def build():
    parts = []
    with s3d.facets(8):
        shell_form = s3d.loft("wooden_bowl_form", s3d.at(s3d.ellipse(120, 80), z=0), s3d.at(s3d.ellipse(245, 185), z=35), s3d.at(s3d.ellipse(280, 220), z=70))
        parts.append(s3d.material(s3d.shell(shell_form, 12, open="+Z"), *WOOD))
        profile = s3d.poly([(-62, -11), (-49, -18), (-27, -10), (0, -7), (27, -10), (49, -18), (62, -11), (62, 11), (49, 18), (27, 10), (0, 7), (-27, 10), (-49, 18), (-62, 11)])
        placements = [(-42, -42, 43, 12), (38, -38, 48, -16), (-35, 26, 58, -24), (40, 30, 62, 26), (-8, -4, 80, 62), (5, 14, 100, -68)]
        for i, (x, y, z, angle) in enumerate(placements):
            cracker = s3d.extrude("crimped_party_cracker_%d" % i, profile, 20)
            parts.append(s3d.at(s3d.material(cracker, *(GOLD if i % 2 == 0 else RED)), x=x, y=y, z=z, rz=angle))
    return s3d.assembly("xmas_christmas_cracker_bowl", *parts)
