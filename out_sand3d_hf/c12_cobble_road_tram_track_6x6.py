"""c12_cobble_road_tram_track_6x6 — 6000x6000x100 mm historic streetcar cobble tile, seated at z=0.

Roadway runs along Y: a 100 mm crowned `rock` (#6e6b65) cobble sett deck over a
`concrete` (#565552) bed, with two flush embedded grooved `brushed_steel` (#8d959e)
tramway rails at exact 1435 mm standard gauge (x = +/-717 mm) flanked by parallel
`rock` (#868178) rail-guard setts.
"""
import sand3d as s3d

W, L = 6000, 6000
BED = ("concrete", "#565552")
RAIL = ("brushed_steel", "#8d959e")
GUARD = ("rock", "#868178")
STONE_A = ("rock", "#6e6b65")
STONE_B = ("rock", "#65625d")

CENTER_X = (-373, -124, 124, 373)                        # 4 courses, w=227
CENTER_Y = (-2260, -753, 754, 2260)                      # 4 blocks x 1480
OUTER_Y = (-2003, 0, 2003)                               # 3 blocks x 1993


def build():
    parts = [s3d.material(s3d.at(s3d.box("road_bed", W, L, 40), z=0), *BED)]

    # embedded grooved tramway rails at 1435 mm gauge
    for sx, tag in ((-1, "l"), (1, "r")):
        rail = s3d.at(s3d.box(f"tram_rail_{tag}", 140, L, 60), x=sx * 717, z=40)
        groove = s3d.at(s3d.box(f"rail_groove_{tag}", 40, L, 30), x=sx * 677, z=76)
        rail = s3d.cut(rail, groove)
        parts.append(s3d.material(rail, *RAIL))
        for gx, gtag in ((sx * 567, "in"), (sx * 867, "out")):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"guard_{tag}_{gtag}", 160, L, 56), x=gx, z=40), *GUARD))

    # crowned cobble deck: centre zone + two outer zones
    for i, xc in enumerate(CENTER_X):
        h = 60 if abs(xc) < 200 else 58
        for k, yc in enumerate(CENTER_Y):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"sett_c{i}_{k}", 227, 1480, h), x=xc, y=yc, z=40),
                *(STONE_A if (i + k) % 2 == 0 else STONE_B)))
    for side in (-1, 1):
        for i in range(8):
            xc = side * (1068 + i * 258)
            h = 58 - min(6, int(6 * (abs(xc) - 1068) / 1900.0))
            for k, yc in enumerate(OUTER_Y):
                parts.append(s3d.material(
                    s3d.at(s3d.box(f"sett_o{side}_{i}_{k}", 242, 1993, h), x=xc, y=yc, z=40),
                    *(STONE_A if (i + k) % 2 == 0 else STONE_B)))
    return s3d.assembly("c12_cobble_road_tram_track_6x6", *parts)
