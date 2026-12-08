"""Carnival knock-down milk-bottle toss booth with 6-can pyramid and 3 softballs."""
import sand3d as s3d

RED = ("velvet", "#dc2626")
CREAM = ("velvet", "#faf7f2")
ALU = ("aluminium", "#e2e8f0")
GOLD = ("brass", "#d4af37")

W, D, H = 1400, 900, 2100


def build():
    parts = []
    # Striped velvet stall counter (1400 x 900 x 920)
    for i in range(7):
        sx = -600 + i * 200
        mat = RED if i % 2 == 0 else CREAM
        parts.append(s3d.at(s3d.material(s3d.box(f"counter_stripe_{i}", 200, D, 920), *mat), x=sx, z=0))

    # Twin striped canopy posts + peaked roof reaching z=2100
    for sx in (-640, 640):
        parts.append(s3d.at(s3d.material(s3d.box(f"canopy_post_{sx}", 60, 60, 1180), *RED), x=sx, y=360, z=920))

    roof_l = s3d.at(s3d.material(s3d.box("canopy_roof_l", 720, D, 40), *RED), x=-350, z=1980, ry=-14)
    roof_r = s3d.at(s3d.material(s3d.box("canopy_roof_r", 720, D, 40), *CREAM), x=350, z=1980, ry=14)
    parts.extend([roof_l, roof_r])

    # 6-can pyramid of aluminium milk cans on counter (z=920..1400)
    with s3d.facets(8):
        for i, (cx, cy) in enumerate([(-240, 0), (-80, 0), (80, 0), (240, 0), (-160, 0), (0, 0)]):
            cz = 920 + (i // 3) * 240
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"milk_can_{i}", 140, 240), *ALU), x=cx, y=cy, z=cz))
            parts.append(s3d.at(s3d.material(s3d.cone(f"milk_can_top_{i}", 140, 60, d2=40), *GOLD), x=cx, y=cy, z=cz + 240))

        # 3 cream velvet softballs resting on counter
        for i, bx in enumerate((-420, 420, 0)):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"softball_{i}", 110), *CREAM), x=bx, y=-280, z=920))

    return s3d.assembly("fest_ball_toss_milk_cans", *parts)
