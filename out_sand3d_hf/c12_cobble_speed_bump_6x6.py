"""c12_cobble_speed_bump_6x6 — 6000x6000x190 mm cobble roadway with integrated speed hump.

Seated at z=0 (roadway along Y): a 100 mm crowned `rock` (#706d67) cobble base carries a
90 mm tall transverse trapezoidal speed hump spanning x=-2550..+2550 across y=-450..+450,
built from alternating black `rubber` (#222428) and high-visibility yellow `painted_metal`
(#e5ba24) chevron segments, leaving 450 mm clear drainage channels along both X gutters.
"""
import sand3d as s3d

W, L = 6000, 6000
BED = ("concrete", "#585754")
STONE_A = ("rock", "#706d67")
STONE_B = ("rock", "#65625d")
BUMP_A = ("rubber", "#222428")
BUMP_B = ("painted_metal", "#e5ba24")

EVEN_Y = (-2260, -753, 754, 2260)
HUMP_PROFILE = [(-450, 0), (450, 0), (250, 134), (-250, 134)]   # (y, z) trapezoid


def build():
    parts = [s3d.material(s3d.at(s3d.box("road_bed", W, L, 60), z=0), *BED)]
    for i in range(12):
        xc = -2750 + i * 500
        drop = int(8 * (abs(xc) / 2750.0) ** 2)
        h = 40 - drop
        for k, yc in enumerate(EVEN_Y):
            parts.append(s3d.material(
                s3d.at(s3d.box(f"sett_{i}_{k}", 484, 1480, h), x=xc, y=yc, z=60),
                *(STONE_A if (i + k) % 2 == 0 else STONE_B)))

    # transverse trapezoidal speed hump: 12 alternating chevron segments
    for k in range(12):
        xc = -2338 + k * 425
        seg = s3d.extrude(
            f"hump_seg_{k}",
            s3d.poly([(-zz, yy) for yy, zz in HUMP_PROFILE]), 421)
        seg = s3d.at(seg, ry=90, x=xc - 210, z=56)   # origin-placed; base sunk into the bed
        parts.append(s3d.material(seg, *(BUMP_A if k % 2 == 0 else BUMP_B)))
    return s3d.assembly("c12_cobble_speed_bump_6x6", *parts)
