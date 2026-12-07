"""plant_snake_tall_ceramic — tall snake plant in fluted white ceramic planter.

340x340x920mm, floor z=0. 12-facet fluted planter (d=280 h=300, ceramic
#EFECE6) with 340mm flanged rim, soil bed, 11 upright tapered sword blades
(heights 460..640, leaf #33663B with #8EA85A accents).
"""
import math
import sand3d as s3d

W, D, H = 340, 340, 920
CERAMIC = ("ceramic", "#EFECE6")
SOIL = ("soil", "#3E2B1E")
LEAF = ("leaf", "#33663B")
LEAF_ALT = ("leaf", "#8EA85A")

POT_H = 292


def build():
    parts = []
    with s3d.facets(12):
        body = s3d.material(
            s3d.at(s3d.shell(s3d.cylinder("planter_body", 296, POT_H), 16,
                             open="+Z"), z=0), *CERAMIC)
        rim = s3d.material(
            s3d.at(s3d.tube("planter_rim", 340, 264, 32), z=POT_H - 36),
            *CERAMIC)
        soil = s3d.material(
            s3d.at(s3d.cylinder("soil_bed", 268, 268), z=12), *SOIL)
    parts += [body, rim, soil]

    heights = (644, 560, 500, 600, 480, 540, 620, 460, 520, 580, 500)
    for i, h in enumerate(heights):
        if i == 0:
            x = y = 0
            w = 80
        elif i < 6:
            a = math.radians(72 * (i - 1) + 20)
            x, y = int(58 * math.cos(a)), int(58 * math.sin(a))
            w = 88
        else:
            a = math.radians(72 * (i - 6) + 56)
            x, y = int(118 * math.cos(a)), int(118 * math.sin(a))
            w = 96
        z0 = 276 - (i % 4) * 4
        mat = LEAF_ALT if i % 4 == 3 else LEAF
        b = s3d.material(
            s3d.at(s3d.wedge("blade_%d" % i, w, 12, h, top=max(w // 4, 10)),
                   x=x, y=y, z=z0), *mat)
        parts.append(b)

    return s3d.assembly("plant_snake_tall_ceramic", *parts)


if __name__ == "__main__":
    s3d.export(build(), "out_sand3d_hf/plant_snake_tall_ceramic.glb")
