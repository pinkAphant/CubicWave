"""Fiddle-leaf fig in a white planter on an open oak cradle."""
import math
import sand3d as s3d

W, D, H = 660, 660, 1480
POT_D, POT_H, POT_Z = 320, 320, 120
CERAMIC = ("ceramic", "#F2EFEA")
OAK = ("oak", "#A57848")
BARK = ("bark", "#6A4B33")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#2B6633")


def radial_points(cx, cy, az, pts):
    a = math.radians(az)
    return [(int(cx + x * math.cos(a) - y * math.sin(a)),
             int(cy + x * math.sin(a) + y * math.cos(a))) for x, y in pts]


def build():
    parts = []
    for i, (x, y) in enumerate(((-112, -112), (112, -112), (112, 112), (-112, 112))):
        parts.append(s3d.material(s3d.at(s3d.box("oak_cradle_leg_%d" % i, 34, 34, 126), x=x, y=y, z=0), *OAK))
    for i, (w, d, x, y) in enumerate(((274, 28, 0, -112), (274, 28, 0, 112), (28, 274, -112, 0), (28, 274, 112, 0))):
        parts.append(s3d.material(s3d.at(s3d.box("oak_cradle_rail_%d" % i, w, d, 28), x=x, y=y, z=100), *OAK))
    with s3d.facets(12):
        pot = s3d.at(s3d.shell(s3d.cylinder("white_ceramic_planter", POT_D, POT_H), 16, open="+Z"), z=POT_Z)
        soil = s3d.at(s3d.cylinder("fig_dark_soil", 292, 34), z=402)
    parts += [s3d.material(pot, *CERAMIC), s3d.material(soil, *SOIL)]

    with s3d.facets(8):
        trunk = s3d.wire("forked_fig_trunk", [(0, 0, 422), (-12, 4, 700), (10, -8, 960), (0, 0, 1180)], 38)
    parts.append(s3d.material(trunk, *BARK))
    violin = [(0, 0), (42, -38), (78, -68), (118, -48), (150, -72),
              (194, -60), (220, -22), (226, 0), (220, 22), (194, 60),
              (150, 72), (118, 48), (78, 68), (42, 38)]
    angles = (0, 90, 180, 270, 35, 145, 215, 325, 60, 150, 240, 330)
    for i, az in enumerate(angles):
        a = math.radians(az)
        z = 704 + i * 70
        reach = 104
        ex, ey = int(reach * math.cos(a)), int(reach * math.sin(a))
        with s3d.facets(6):
            twig = s3d.wire("fig_twig_%02d" % i, [(0, 0, min(z - 45, 1160)), (ex // 2, ey // 2, z - 18), (ex, ey, z)], 14)
        parts.append(s3d.material(twig, *BARK))
        blade = s3d.extrude("violin_leaf_%02d" % i, s3d.poly(radial_points(ex, ey, az, violin)), 12)
        parts.append(s3d.material(s3d.at(blade, z=z - 6), *LEAF))

    return s3d.assembly("plant_fiddle_leaf_fig", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_fiddle_leaf_fig.glb")
