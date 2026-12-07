"""Two-tier Boston fern in a fluted sage pedestal bowl."""
import math
import sand3d as s3d

W, D, H = 640, 640, 740
BOWL_D, BOWL_H = 280, 280
CERAMIC = ("ceramic", "#7D9285")
SOIL = ("soil", "#3E2B1E")
LEAF_A = ("leaf", "#468C3F")
LEAF_B = ("leaf", "#5AA34E")


def radial_points(az, pts):
    a = math.radians(az)
    return [(int(x * math.cos(a) - y * math.sin(a)),
             int(x * math.sin(a) + y * math.cos(a))) for x, y in pts]


def build():
    parts = []
    with s3d.facets(12):
        base = s3d.at(s3d.cylinder("pedestal_foot", 210, 28), z=0)
        stem = s3d.at(s3d.cylinder("pedestal_column", 92, 184), z=28)
        bowl = s3d.at(s3d.revolve("fluted_sage_bowl", s3d.poly([
            (0, 0), (70, 0), (140, 258), (138, 280), (120, 280),
            (122, 260), (58, 18), (0, 18)
        ])), z=212)
        soil = s3d.at(s3d.dome("fern_soil_crown", 232, 32), z=456)
    parts += [s3d.material(base, *CERAMIC), s3d.material(stem, *CERAMIC),
              s3d.material(bowl, *CERAMIC), s3d.material(soil, *SOIL)]
    with s3d.facets(8):
        crown_stem = s3d.at(s3d.cylinder("fern_crown_stem", 24, 268), z=460)
    parts.append(s3d.material(crown_stem, *LEAF_A))
    frond = [(0, 0), (52, -14), (82, -44), (104, -18), (142, -60),
             (162, -28), (204, -66), (224, -30), (270, -50), (310, 0),
             (270, 50), (224, 30), (204, 66), (162, 28), (142, 60),
             (104, 18), (82, 44), (52, 14)]
    frond = [(320 if x == 310 else x, y) for x, y in frond]
    for tier in range(2):
        for i in range(8):
            idx = tier * 8 + i
            az = i * 45 + tier * 22.5
            scale = 1.0 if tier == 0 else 0.76
            z = (470 if tier == 0 else 693) + i * 5
            pts = [(int(x * scale), int(y * scale)) for x, y in frond]
            blade = s3d.extrude("arching_frond_%02d" % idx, s3d.poly(radial_points(az, pts)), 12)
            parts.append(s3d.material(s3d.at(blade, z=z), *(LEAF_A if tier == 0 else LEAF_B)))

    return s3d.assembly("plant_fern_boston_pedestal", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_fern_boston_pedestal.glb")
