"""planter_ceramic_fluted_cradle — fluted white pot in oak X-cradle stand.

340x340x440mm, floor z=0. Crossed oak cradle bars (32 wide, oak #A57848)
with four corner posts holding a 12-facet fluted hollow ceramic pot
(d=296 h=280 at z=156..436, ceramic #F2EFE9, hollow cavity) with a 340mm
rim flange at z=410..440.
"""
import sand3d as s3d

W, D, H = 340, 340, 440
OAK = ("oak", "#A57848")
CERAMIC = ("ceramic", "#F2EFE9")


def diag_pts(sign, c, t):
    base = [(-c - t, -c + t), (-c + t, -c - t),
            (c + t, c - t), (c - t, c + t)]
    if sign > 0:
        return base
    return [(-y, x) for x, y in base]


def build():
    parts = []
    for i, sign in enumerate((1, -1)):
        z = 8 if i == 0 else 32
        bar = s3d.material(
            s3d.at(s3d.extrude("cradle_x_%d" % i,
                               s3d.poly(diag_pts(sign, 150, 16)), 28),
                   z=z), *OAK)
        parts.append(bar)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.material(
            s3d.at(s3d.box("cradle_post_%d" % i, 32, 32, 190),
                   x=sx * 95, y=sy * 95, z=0), *OAK))

    with s3d.facets(12):
        pot = s3d.material(
            s3d.at(s3d.shell(s3d.cylinder("fluted_pot", 296, 280), 18,
                             open="+Z"), z=140), *CERAMIC)
        rim = s3d.material(
            s3d.at(s3d.tube("pot_rim", 340, 288, 30), z=410), *CERAMIC)

    return s3d.assembly("planter_ceramic_fluted_cradle", *parts, pot, rim)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/planter_ceramic_fluted_cradle.glb")
