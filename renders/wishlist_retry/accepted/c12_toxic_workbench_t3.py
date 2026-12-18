"""Rust C12 toxic skin workbench t3 seated at z=0: acid green (#65c728) and corroded iron (#4a4e52) tier-3 industrial workbench with vise, pegboard back, and overhead lamp. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BENCH_W = 1600
BENCH_D = 750
BENCH_H = 900
TOP_T = 50
LEG_W = 60
STEEL = ("steel", "#4A4E52")
GREEN = ("painted_metal", "#65C728")
DARK = ("painted_metal", "#23282D")
LAMP = ("light", "#E8FF9A")


def build():
    parts = []
    # Four corner legs seated at z=0
    for name, lx, ly in [
        ("leg_fl", -BENCH_W // 2 + 80, -BENCH_D // 2 + 80),
        ("leg_fr", BENCH_W // 2 - 80, -BENCH_D // 2 + 80),
        ("leg_bl", -BENCH_W // 2 + 80, BENCH_D // 2 - 80),
        ("leg_br", BENCH_W // 2 - 80, BENCH_D // 2 - 80),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(name, LEG_W, LEG_W, BENCH_H - TOP_T), *STEEL), x=lx, y=ly, z=0))

    # Lower shelf + upper worktop
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", BENCH_W - 120, BENCH_D - 120, 30), *STEEL), z=220))
    top = s3d.chamfer(s3d.material(s3d.box("worktop", BENCH_W, BENCH_D, TOP_T), *GREEN), 8)
    parts.append(s3d.at(top, z=BENCH_H - TOP_T))

    # Rear pegboard + tool rail
    parts.append(s3d.at(s3d.material(s3d.box("pegboard", BENCH_W - 160, 24, 480), *DARK), y=BENCH_D // 2 - 24, z=BENCH_H))
    parts.append(s3d.at(s3d.material(s3d.box("tool_rail", BENCH_W - 240, 30, 30), *STEEL), y=BENCH_D // 2 - 40, z=BENCH_H + 320))

    # Side vise on -X end
    vise_base = s3d.at(s3d.material(s3d.box("vise_base", 180, 220, 140), *STEEL), x=-BENCH_W // 2 + 90, y=-120, z=BENCH_H)
    vise_jaw = s3d.at(s3d.material(s3d.box("vise_jaw", 180, 60, 160), *DARK), x=-BENCH_W // 2 + 90, y=-260, z=BENCH_H)
    parts.extend([vise_base, vise_jaw])

    # Overhead task lamp post + shade + glowing bulb
    parts.append(s3d.at(s3d.material(s3d.box("lamp_post", 36, 36, 520), *STEEL), x=BENCH_W // 2 - 120, y=BENCH_D // 2 - 60, z=BENCH_H))
    with s3d.facets(8):
        shade = s3d.cone("lamp_shade", 220, 120, d2=80)
        bulb = s3d.sphere("lamp_bulb", 60)
    parts.append(s3d.at(s3d.material(shade, *DARK), x=BENCH_W // 2 - 120, y=BENCH_D // 2 - 140, z=BENCH_H + 440))
    parts.append(s3d.at(s3d.material(bulb, *LAMP), x=BENCH_W // 2 - 120, y=BENCH_D // 2 - 140, z=BENCH_H + 420))

    return s3d.assembly("c12_toxic_workbench_t3", *parts)
