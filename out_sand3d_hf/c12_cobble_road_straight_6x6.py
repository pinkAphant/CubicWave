"""c12_cobble_road_straight_6x6 — 6000x6000x100 mm crowned two-lane cobble roadway, seated at z=0.

Roadway runs along Y: a 60 mm `concrete` (#585754) mortar bed topped by staggered grey/warm
`rock` (#706d67 / #7d7870 / #62605b) chamfered sett courses rising to the 100 mm centre crown,
bordered by flush 300 mm longitudinal `rock` (#89857d) gutter soldier bands along both X edges.
"""
import sand3d as s3d

W, L, H = 6000, 6000, 100
BED = ("concrete", "#585754")
BAND = ("rock", "#89857d")
STONES = [("rock", "#706d67"), ("rock", "#7d7870"), ("rock", "#62605b")]

EVEN_Y = (-2260, -753, 754, 2260)                        # 4 blocks x 1480
ODD_Y = (-2408, -1204, 0, 1204, 2408)                    # 5 blocks x 1184


def build():
    parts = [s3d.material(s3d.at(s3d.box("road_bed", W, L, 60), z=0), *BED)]
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"soldier_band_{tag}", 300, L, 40), x=sx * 2850, z=60), *BAND))
    for i in range(18):
        xc = -2550 + i * 300
        drop = int(10 * (abs(xc) / 2700.0) ** 2)
        h = 40 - drop
        ys = EVEN_Y if i % 2 == 0 else ODD_Y
        bl = 1480 if i % 2 == 0 else 1184
        for k, yc in enumerate(ys):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"sett_{i}_{k}", 284, bl, h), x=xc, y=yc, z=60),
                *STONES[(i + k) % 3]))
    return s3d.assembly("c12_cobble_road_straight_6x6", *parts)
