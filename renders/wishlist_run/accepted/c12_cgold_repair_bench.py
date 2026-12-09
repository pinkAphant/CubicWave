"""Royal cobalt and leaf-gold heavy repair bench with anvil horn, vise, and tool rack."""
import sand3d as s3d

COBALT = ("painted_metal", "#1B3B8C")
GOLD = ("brass", "#E0B441")
STEEL = ("brushed_steel", "#B8C2CC")
DARK = ("steel", "#23282D")

BENCH_W = 1400
BENCH_D = 700
BENCH_H = 900


def build():
    parts = []
    # Four cobalt bench legs at z=0..820
    for lx in (-620, 620):
        for ly in (-270, 270):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 70, 70, 820), *COBALT), x=lx, y=ly, z=0))

    # Lower cobalt shelf at z=220..260
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1240, 540, 40), *COBALT), x=0, y=0, z=220))

    # Thick cobalt benchtop at z=820..900
    top = s3d.at(s3d.material(s3d.box("bench_top", BENCH_W, BENCH_D, 80), *COBALT), x=0, y=0, z=820)
    parts.append(top)

    # Gold front edge trim strip
    parts.append(s3d.at(s3d.material(s3d.box("gold_front_trim", BENCH_W, 20, 40), *GOLD), x=0, y=-360, z=840))

    # Rear tool rack uprights + crossbar at z=900..1400
    for rx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{rx}", 40, 40, 500), *GOLD), x=rx, y=310, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", 1240, 40, 40), *GOLD), x=0, y=310, z=1360))

    # Hanging steel tools on rack
    for tx in (-300, -100, 100, 300):
        parts.append(s3d.at(s3d.material(s3d.box(f"tool_{tx}", 24, 24, 220), *STEEL), x=tx, y=290, z=1120))

    # Left: heavy dark steel anvil with horn at z=900..1180
    anvil_base = s3d.at(s3d.material(s3d.box("anvil_base", 320, 220, 100), *DARK), x=-420, y=-40, z=900)
    anvil_waist = s3d.at(s3d.material(s3d.box("anvil_waist", 200, 140, 80), *DARK), x=-420, y=-40, z=1000)
    anvil_face = s3d.at(s3d.material(s3d.box("anvil_face", 340, 180, 100), *DARK), x=-420, y=-40, z=1080)
    with s3d.facets(8):
        anvil_horn = s3d.at(s3d.material(s3d.cone("anvil_horn", 120, 200, d2=20), *DARK), x=-250, y=-40, z=1130, ry=90)
    parts.extend([anvil_base, anvil_waist, anvil_face, anvil_horn])

    # Right: cobalt vise with gold jaws and steel screw handle
    vise_base = s3d.at(s3d.material(s3d.box("vise_base", 220, 200, 120), *COBALT), x=460, y=-180, z=900)
    vise_jaw = s3d.at(s3d.material(s3d.box("vise_jaw", 220, 60, 160), *GOLD), x=460, y=-300, z=940)
    with s3d.facets(8):
        vise_screw = s3d.at(s3d.material(s3d.cylinder("vise_screw", 36, 140), *STEEL), x=460, y=-330, z=1000, rx=90)
    parts.extend([vise_base, vise_jaw, vise_screw])

    return s3d.assembly("c12_cgold_repair_bench", *parts)
