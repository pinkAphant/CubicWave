"""1970s pleated pickup bench seat with tubular under-frame."""
import sand3d as s3d

LEATHER = ("leather", "#8A5A38")
STEEL = ("steel", "#2C3034")

WIDTH = 1480
DEPTH = 680
HEIGHT = 780


def build():
    parts = []
    # Steel tubular under-frame seated at z=0
    for side, sx in (("left", -640), ("right", 640)):
        leg_f = s3d.at(s3d.material(s3d.box(f"frame_leg_f_{side}", 42, 42, 320), *STEEL), x=sx, y=-240, z=0)
        leg_b = s3d.at(s3d.material(s3d.box(f"frame_leg_b_{side}", 42, 42, 320), *STEEL), x=sx, y=240, z=0)
        rail = s3d.at(s3d.material(s3d.box(f"frame_side_rail_{side}", 42, 560, 42), *STEEL), x=sx, z=300)
        parts.extend([leg_f, leg_b, rail])
    cross_rail = s3d.at(s3d.material(s3d.box("frame_cross_rail", 1320, 42, 42), *STEEL), y=240, z=300)
    parts.append(cross_rail)

    # Wide leather ribbed cushion (z=340..440)
    cushion = s3d.at(s3d.material(s3d.box("leather_seat_cushion", WIDTH, DEPTH, 100), *LEATHER), z=340)
    parts.append(cushion)
    for i in range(7):
        px = -600 + i * 200
        pleat = s3d.at(s3d.material(s3d.box(f"seat_pleat_{i}", 24, DEPTH - 40, 16), *LEATHER), x=px, z=436)
        parts.append(pleat)

    # Folding backrest (z=440..780)
    backrest = s3d.at(s3d.material(s3d.box("leather_backrest", WIDTH, 120, 340), *LEATHER), y=280, z=440)
    parts.append(backrest)
    for i in range(7):
        px = -600 + i * 200
        pleat = s3d.at(s3d.material(s3d.box(f"back_pleat_{i}", 24, 16, 300), *LEATHER), x=px, y=216, z=460)
        parts.append(pleat)

    return s3d.assembly("interior_pickup_bench_seat", *parts)
