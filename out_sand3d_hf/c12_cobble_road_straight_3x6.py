"""c12_cobble_road_straight_3x6 — 3000x6000x100 mm narrow old-town cobble street, seated at z=0.

Roadway runs along Y with a 100 mm centre crown: a 60 mm `concrete` (#585754) mortar bed
carries staggered warm-grey `rock` (#736f68 / #63605b) chamfered sett courses, flanked by
recessed 240 mm `concrete` (#686865) gutter channels along both X edges.
"""
import sand3d as s3d

W, L, H = 3000, 6000, 100
BED = ("concrete", "#585754")
GUTTER = ("concrete", "#686865")
STONE_A = ("rock", "#736f68")
STONE_B = ("rock", "#63605b")

DROPS = (8, 6, 4, 2, 0, 2, 4, 6, 8)          # crown: centre course tallest (top z=100)
EVEN_Y = (-2520, -1512, -504, 504, 1512, 2520)          # 6 blocks x 960
ODD_Y = (-2772, -2016, -1008, 0, 1008, 2016, 2772)      # 5 x 960 + 2 x 456 ends
ODD_L = (456, 960, 960, 960, 960, 960, 456)


def build():
    parts = [s3d.material(s3d.at(s3d.box("road_bed", W, L, 60), z=0), *BED)]
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"gutter_{tag}", 240, L, 20), x=sx * 1380, z=60), *GUTTER))
    for i in range(9):
        xc = -1120 + i * 280
        h = 40 - DROPS[i]
        if i % 2 == 0:
            blocks = [(yc, 960) for yc in EVEN_Y]
        else:
            blocks = list(zip(ODD_Y, ODD_L))
        for k, (yc, bl) in enumerate(blocks):
            mat = STONE_A if (i + k) % 2 == 0 else STONE_B
            parts.append(s3d.material(
                s3d.at(s3d.box(f"sett_{i}_{k}", 264, bl, h), x=xc, y=yc, z=60), *mat))
    return s3d.assembly("c12_cobble_road_straight_3x6", *parts)
