"""bakers_rack_5tier_steel_oak — open 5-tier baker's rack, braced steel frame.

900x440x1780mm, open front at -Y, floor z=0. Black square-tube uprights
(28x28, steel #2B2F34) with stepped rear brace rails and an S-hook rail;
oak shelves (oak #A67948) at z=160, 490, thick counter 860..900, and two
upper shelves at z=1380 and z=1690 — doorless open shelving throughout.
"""
import sand3d as s3d

W, D, H = 900, 440, 1780
STEEL = ("steel", "#2B2F34")
OAK = ("oak", "#A67948")

UP = 28
UX, UY = 450 - 14, 220 - 14   # upright centers: +/-436, +/-206


def build():
    parts = []
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
        parts.append(s3d.material(
            s3d.at(s3d.box("upright_%d" % i, UP, UP, H),
                   x=sx * UX, y=sy * UY, z=0), *STEEL))

    def shelf(name, w, d, z0, h):
        return s3d.material(
            s3d.at(s3d.box(name, w, d, h), z=z0), *OAK)

    parts.append(shelf("shelf_lower_1", 868, D - 36, 160, 28))
    parts.append(shelf("shelf_lower_2", 868, D - 36, 490, 28))
    parts.append(shelf("counter_worktop", 884, D - 8, 860, 40))
    parts.append(shelf("shelf_upper_1", 868, 400, 1380, 28))
    parts.append(shelf("shelf_upper_2", 868, 400, 1690, 28))

    # stepped rear brace rails (zigzag ladder bracing across the back)
    with s3d.facets(12):
        for i, z in enumerate((300, 620, 940, 1260, 1580)):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder("brace_rail_%d" % i, 20, 880),
                       x=-440, y=UY + 4, z=z, ry=90), *STEEL))

        # S-hook rail flush under the first upper shelf, upright to upright
        parts.append(s3d.material(
            s3d.at(s3d.cylinder("s_hook_rail", 16, 880), x=-440, y=-60,
                   z=1372, ry=90), *STEEL))
    with s3d.facets(8):
        for i, hx in enumerate((-180, 120)):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder("s_hook_rod_%d" % i, 12, 26), x=hx + 28,
                       y=-60, z=1351), *STEEL))
            parts.append(s3d.material(
                s3d.at(s3d.torus("s_hook_loop_%d" % i, 56, 10), x=hx, y=-60,
                       z=1342), *STEEL))

    return s3d.assembly("bakers_rack_5tier_steel_oak", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/bakers_rack_5tier_steel_oak.glb")
