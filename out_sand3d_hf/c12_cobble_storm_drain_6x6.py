"""c12_cobble_storm_drain_6x6 — 6000x6000x100 mm cobble street tile with twin curbside storm drains.

Seated at z=0 (roadway along Y): a 100 mm crowned `rock` (#706d67) cobble roadway with sloped
`rock` (#89857d) gutter channels along both X edges funneling into two recessed 500x900 mm
cast-iron (`steel` #373c42) slotted catch-basin grates over dark 40 mm recessed sump pockets.
"""
import sand3d as s3d

W, L = 6000, 6000
BED = ("concrete", "#585754")
GUTTER = ("rock", "#89857d")
IRON = ("steel", "#373c42")
SUMP = ("steel", "#26292e")
STONE_A = ("rock", "#706d67")
STONE_B = ("rock", "#62605b")

EVEN_Y = (-2260, -753, 754, 2260)
ODD_Y = (-2408, -1204, 0, 1204, 2408)


def build():
    parts = [s3d.material(s3d.at(s3d.box("road_bed", W, L, 40), z=0), *BED)]

    # crowned cobble field between the 500 mm gutters (x in [-2500, 2500])
    for i in range(16):
        xc = -2344 + i * 313
        drop = int(9 * (abs(xc) / 2500.0) ** 2)
        h = 60 - drop
        ys = EVEN_Y if i % 2 == 0 else ODD_Y
        bl = 1480 if i % 2 == 0 else 1184
        for k, yc in enumerate(ys):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"sett_{i}_{k}", 296, bl, h), x=xc, y=yc, z=40),
                *(STONE_A if (i + k) % 2 == 0 else STONE_B)))

    # sloped gutter channels, split around the catch basins at y=0
    for sx, tag in ((-1, "l"), (1, "r")):
        prof = [(0, 0), (500, 0), (500, 45), (0, 60)]
        if sx < 0:
            prof = [(0, 0), (500, 0), (500, 60), (0, 45)]
        for seg, yc in (("a", -1725), ("b", 1725)):
            g = s3d.extrude(f"gutter_{tag}_{seg}", s3d.poly(prof), 2550)
            g = s3d.at(g, rx=90, x=sx * 2750 - 250, y=yc + 1275, z=40)
            parts.append(s3d.material(g, *GUTTER))
        # recessed sump pocket + slotted catch-basin grate
        parts.append(s3d.material(
            s3d.at(s3d.box(f"sump_{tag}", 460, 860, 42), x=sx * 2750, y=0, z=14), *SUMP))
        for b in range(7):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"grate_{tag}_{b}", 500, 80, 22),
                       x=sx * 2750, y=-408 + b * 136, z=52), *IRON))
    return s3d.assembly("c12_cobble_storm_drain_6x6", *parts)
