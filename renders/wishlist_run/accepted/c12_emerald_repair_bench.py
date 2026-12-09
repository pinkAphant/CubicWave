"""Rust C12 emerald skin repair bench with anvil horn, tool rack, and clamped vise."""
import sand3d as s3d

EMERALD = ("painted_metal", "#146B3A")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#343A40")
WOOD = ("oak", "#7A5230")

BENCH_W = 1400
BENCH_D = 700
BENCH_H = 900


def build():
    parts = []
    # Four heavy steel legs at z=0..820
    with s3d.facets(8):
        for lx in (-620, 620):
            for ly in (-270, 270):
                leg = s3d.at(
                    s3d.material(s3d.cylinder(f"bench_leg_{lx}_{ly}", 64, 820), *STEEL),
                    x=lx,
                    y=ly,
                    z=0,
                )
                parts.append(leg)

    # Lower emerald shelf at z=240..280
    lower_shelf = s3d.at(
        s3d.material(s3d.box("lower_emerald_shelf", BENCH_W - 120, BENCH_D - 100, 40), *EMERALD),
        x=0,
        y=0,
        z=240,
    )
    parts.append(lower_shelf)

    # Thick oak benchtop at z=820..900
    benchtop = s3d.at(
        s3d.material(s3d.box("oak_benchtop", BENCH_W, BENCH_D, 80), *WOOD),
        x=0,
        y=0,
        z=820,
    )
    parts.append(benchtop)

    # Brass vise on front-left (-X)
    vise_base = s3d.at(
        s3d.material(s3d.box("vise_base", 220, 220, 120), *BRASS),
        x=-520,
        y=-260,
        z=900,
    )
    vise_jaw = s3d.at(
        s3d.material(s3d.box("vise_jaw", 220, 60, 140), *BRASS),
        x=-520,
        y=-380,
        z=900,
    )
    with s3d.facets(8):
        vise_screw = s3d.at(
            s3d.material(s3d.cylinder("vise_screw", 36, 140), *STEEL),
            x=-520,
            y=-380,
            z=970,
            rx=90,
        )
        parts.extend([vise_base, vise_jaw, vise_screw])

    # Anvil horn on right (+X)
    anvil_base = s3d.at(
        s3d.material(s3d.box("anvil_base", 260, 200, 100), *STEEL),
        x=480,
        y=40,
        z=900,
    )
    anvil_face = s3d.at(
        s3d.material(s3d.box("anvil_face", 220, 160, 120), *STEEL),
        x=480,
        y=40,
        z=1000,
    )
    with s3d.facets(8):
        anvil_horn = s3d.at(
            s3d.material(s3d.cone("anvil_horn", 110, 220, d2=20), *STEEL),
            x=590,
            y=40,
            z=1060,
            ry=90,
        )
        parts.extend([anvil_base, anvil_face, anvil_horn])

    # Rear tool rack uprights + crossbar at +Y
    for rx in (-420, 420):
        rack_post = s3d.at(
            s3d.material(s3d.box(f"tool_rack_post_{rx}", 40, 40, 420), *EMERALD),
            x=rx,
            y=310,
            z=900,
        )
        parts.append(rack_post)
    rack_bar = s3d.at(
        s3d.material(s3d.box("tool_rack_bar", 880, 36, 36), *BRASS),
        x=0,
        y=310,
        z=1280,
    )
    parts.append(rack_bar)

    return s3d.assembly("c12_emerald_repair_bench", *parts)
