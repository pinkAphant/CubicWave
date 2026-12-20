"""Rust C12 obsidian skin repair bench seated at z=0."""
import sand3d as s3d

BENCH_W = 1400
BENCH_D = 700
BENCH_H = 900
TOP_T = 60
LEG_W = 80

OBSIDIAN = ("rock", "#16161A")
MOLTEN = ("light", "#FF5A1F")
STEEL = ("brushed_steel", "#7A828A")
DARK_STEEL = ("steel", "#363C44")


def build():
    parts = []
    # Four heavy steel legs seated at z=0
    for idx, (lx, ly) in enumerate(((-620, -270), (620, -270), (-620, 270), (620, 270))):
        leg = s3d.at(
            s3d.material(s3d.box(f"bench_leg_{idx}", LEG_W, LEG_W, BENCH_H - TOP_T), *DARK_STEEL),
            x=lx,
            y=ly,
            z=0,
        )
        parts.append(leg)

    # Lower storage shelf
    shelf = s3d.at(
        s3d.material(s3d.box("lower_shelf", BENCH_W - 160, BENCH_D - 120, 36), *OBSIDIAN),
        z=240,
    )
    parts.append(shelf)

    # Thick obsidian worktop
    top = s3d.at(
        s3d.material(s3d.box("obsidian_worktop", BENCH_W, BENCH_D, TOP_T), *OBSIDIAN),
        z=BENCH_H - TOP_T,
    )
    parts.append(top)

    # Molten orange front apron & back tool rack rail
    apron = s3d.at(
        s3d.material(s3d.box("molten_front_apron", BENCH_W - 120, 24, 120), *MOLTEN),
        y=-(BENCH_D // 2) + 12,
        z=BENCH_H - TOP_T - 120,
    )
    back_rail = s3d.at(
        s3d.material(s3d.box("back_tool_rail", BENCH_W - 160, 40, 280), *OBSIDIAN),
        y=(BENCH_D // 2) - 40,
        z=BENCH_H,
    )
    parts.extend([apron, back_rail])

    # Forging anvil on left side of worktop
    anvil_base = s3d.at(
        s3d.material(s3d.box("anvil_base", 260, 180, 100), *DARK_STEEL),
        x=-420,
        y=-40,
        z=BENCH_H,
    )
    anvil_body = s3d.at(
        s3d.material(s3d.box("anvil_body", 340, 160, 140), *DARK_STEEL),
        x=-420,
        y=-40,
        z=BENCH_H + 100,
    )
    with s3d.facets(8):
        anvil_horn = s3d.at(
            s3d.material(s3d.cone("anvil_horn", 140, 220, d2=24), *DARK_STEEL),
            x=-250,
            y=-40,
            z=BENCH_H + 170,
            ry=90,
        )
    parts.extend([anvil_base, anvil_body, anvil_horn])

    # Clamped vise on right front corner
    vise_base = s3d.at(
        s3d.material(s3d.box("vise_base", 180, 160, 140), *STEEL),
        x=520,
        y=-220,
        z=BENCH_H,
    )
    vise_jaw = s3d.at(
        s3d.material(s3d.box("vise_jaw", 180, 50, 120), *MOLTEN),
        x=520,
        y=-325,
        z=BENCH_H + 20,
    )
    parts.extend([vise_base, vise_jaw])

    return s3d.assembly("c12_obsidian_repair_bench", *parts)
