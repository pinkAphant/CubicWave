"""Woven carbon and anodized red heavy repair bench with anvil horn, tool rack, and vise."""
import sand3d as s3d

BENCH_W = 1400
BENCH_D = 700
BENCH_H = 900
TOP_T = 60

CARBON = ("painted_metal", "#1E2024")
RED = ("painted_metal", "#D92B2B")
STEEL = ("brushed_steel", "#AEB6BE")
DARK = ("painted_metal", "#23262A")


def build():
    parts = []
    # Four heavy steel legs at z=0..840
    for lx in (-640, 640):
        for ly in (-290, 290):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 60, 60, BENCH_H - TOP_T), *DARK), x=lx, y=ly, z=0))

    # Lower shelf
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", BENCH_W - 120, BENCH_D - 120, 30), *CARBON), z=220))

    # Thick carbon fiber benchtop
    top = s3d.at(s3d.material(s3d.box("carbon_top", BENCH_W, BENCH_D, TOP_T), *CARBON), z=BENCH_H - TOP_T)
    parts.append(top)

    # Anodized red front apron & vise jaw
    parts.append(s3d.at(s3d.material(s3d.box("front_apron", BENCH_W - 120, 30, 120), *RED), y=-320, z=BENCH_H - TOP_T - 120))
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 140), *RED), x=-520, y=-240, z=BENCH_H))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 180, 50, 160), *STEEL), x=-520, y=-360, z=BENCH_H))

    # Rear tool rack uprights + pegboard
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_l", 40, 40, 480), *RED), x=-620, y=310, z=BENCH_H))
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_r", 40, 40, 480), *RED), x=620, y=310, z=BENCH_H))
    parts.append(s3d.at(s3d.material(s3d.box("tool_pegboard", BENCH_W - 80, 24, 360), *CARBON), y=310, z=BENCH_H + 100))

    # Anvil horn on right side of benchtop
    with s3d.facets(8):
        anvil_base = s3d.at(s3d.material(s3d.cylinder("anvil_foot", 180, 60), *DARK), x=420, y=0, z=BENCH_H)
        anvil_body = s3d.at(s3d.material(s3d.box("anvil_body", 260, 140, 140), *DARK), x=420, y=0, z=BENCH_H + 60)
        anvil_horn = s3d.at(s3d.material(s3d.cone("anvil_horn", 120, 220, d2=20), *DARK), x=550, y=0, z=BENCH_H + 130, ry=90)
        parts.extend([anvil_base, anvil_body, anvil_horn])

    return s3d.assembly("c12_carbon_repair_bench", *parts)
