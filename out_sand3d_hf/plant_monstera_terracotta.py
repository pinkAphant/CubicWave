"""Monstera with nine split-lobe leaves in a hollow terracotta pot."""
import math
import sand3d as s3d

W, D, H = 680, 680, 1080
POT_D, POT_H = 300, 290
TERRA = ("ceramic", "#B85B3C")
SOIL = ("soil", "#3E2B1E")
STEM = ("leaf", "#2E6A36")
LEAF_A = ("leaf", "#347A3E")
LEAF_B = ("leaf", "#296331")


def radial_points(cx, cy, az, pts):
    a = math.radians(az)
    return [(int(cx + x * math.cos(a) - y * math.sin(a)),
             int(cy + x * math.sin(a) + y * math.cos(a))) for x, y in pts]


def build():
    parts = []
    with s3d.facets(12):
        pot = s3d.revolve("flared_terracotta_pot", s3d.poly([
            (0, 0), (105, 0), (150, 290), (132, 290), (92, 18), (0, 18)
        ]))
        saucer = s3d.revolve("terracotta_drip_saucer", s3d.poly([
            (0, 0), (126, 0), (132, 18), (116, 18), (110, 10), (0, 10)
        ]))
        parts += [s3d.material(s3d.at(pot, z=4), *TERRA), s3d.material(saucer, *TERRA)]
        parts.append(s3d.material(s3d.at(s3d.dome("domed_soil", 280, 44), z=240), *SOIL))

    leaf = [(0, 0), (42, -30), (70, -76), (94, -50), (116, -94),
            (142, -65), (182, -82), (214, -42), (226, 0),
            (202, 46), (164, 72), (142, 48), (112, 92), (92, 48),
            (64, 72), (42, 30)]
    angles = (0, 90, 180, 270, 45, 135, 225, 315, 30)
    for i, az in enumerate(angles):
        a = math.radians(az)
        root_r = 28 + (i % 3) * 9
        tip_r = 114
        z = 786 + (i % 5) * 72
        sx, sy = int(root_r * math.cos(a)), int(root_r * math.sin(a))
        ex, ey = int(tip_r * math.cos(a)), int(tip_r * math.sin(a))
        with s3d.facets(8):
            stem = s3d.wire("arched_stem_%02d" % i,
                            [(sx, sy, 270), (sx * 2, sy * 2, 420),
                             (ex, ey, z - 100), (ex, ey, z)], 16)
        parts.append(s3d.material(stem, *STEM))
        pts = leaf
        blade = s3d.extrude("fenestrated_leaf_%02d" % i,
                            s3d.poly(radial_points(ex, ey, az, pts)), 12)
        parts.append(s3d.material(s3d.at(blade, z=z - 6), *(LEAF_A if i % 2 else LEAF_B)))

    return s3d.assembly("plant_monstera_terracotta", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_monstera_terracotta.glb")
