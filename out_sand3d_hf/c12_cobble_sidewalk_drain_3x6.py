"""c12_cobble_sidewalk_drain_3x6 — 3000x6000x150 mm cobble sidewalk with curbside storm-drain throat.

Seated at z=0, curb facing +X: a `rock` (#7b7770) paved walkway and 500 mm granite `rock`
(#928e86) curb with a hooded 1100 mm wide dark `steel` (#373c42) cast-iron curb-inlet throat
cut into the curb face, plus a round bolted `steel` inspection manhole cover flush at z=150 mm.
"""
import sand3d as s3d

W, L, H = 3000, 6000, 150
BED = ("rock", "#74706a")
CURB = ("rock", "#928e86")
IRON = ("steel", "#373c42")
PAVER_A = ("rock", "#7b7770")
PAVER_B = ("rock", "#716d66")

COLS_X = (-1260, -760, -260, 240, 740)
ROWS_Y = (-2500, -1500, -500, 500, 1500, 2500)           # flags 480x980


def build():
    parts = [s3d.material(s3d.at(s3d.box("walk_bed", 2500, L, 130), x=-250, z=0), *BED)]

    # granite curb split around the 1100 mm inlet throat
    for tag, yc in (("n", 1775), ("s", -1775)):
        curb = s3d.at(s3d.box(f"curb_{tag}", 500, 2450, 150), x=1250, y=yc, z=0)
        parts.append(s3d.material(s3d.chamfer(curb, 15), *CURB))

    # hooded cast-iron curb-inlet throat (recessed 40 mm from the curb face)
    parts.append(s3d.material(
        s3d.at(s3d.box("inlet_lintel", 460, 1100, 50), x=1230, y=0, z=100), *IRON))
    for tag, yc in (("n", 510), ("s", -510)):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"inlet_cheek_{tag}", 460, 80, 100), x=1230, y=yc, z=0), *IRON))
    parts.append(s3d.material(
        s3d.at(s3d.box("inlet_back", 20, 940, 100), x=1010, y=0, z=0), *IRON))

    # paver flags (skipping the manhole footprint)
    for i, xc in enumerate(COLS_X):
        for k, yc in enumerate(ROWS_Y):
            if xc in (-260, 240, 740) and yc in (-500, 500):
                continue
            parts.append(s3d.material(
                s3d.at(s3d.box(f"flag_{i}_{k}", 480, 980, 20), x=xc, y=yc, z=130),
                *(PAVER_A if (i + k) % 2 == 0 else PAVER_B)))

    # round bolted inspection manhole, flush at z=150 with two lifting slots
    with s3d.facets(16):
        manhole = s3d.at(s3d.cylinder("manhole_cover", 700, 20), x=240, y=0, z=130)
    for tag, yc in (("a", -120), ("b", 120)):
        slot = s3d.at(s3d.box(f"manhole_slot_{tag}", 140, 40, 14), x=240, y=yc, z=140)
        manhole = s3d.cut(manhole, slot)
    parts.append(s3d.material(manhole, *IRON))
    return s3d.assembly("c12_cobble_sidewalk_drain_3x6", *parts)
