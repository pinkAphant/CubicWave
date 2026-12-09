"""Rust C12 ivory skin repair bench seated at z=0: aged ivory and walnut heavy repair bench with anvil horn, tool rack, and clamped vise."""
import sand3d as s3d

IVORY = ("painted_metal", "#E8E0CF")
WALNUT = ("walnut", "#4E3222")
STEEL = ("brushed_steel", "#AEB5BC")
DARK = ("steel", "#3A3F45")


def build():
    parts = []
    # Four walnut legs at z=0..820
    for i, (lx, ly) in enumerate(((-620, -390), (620, -390), (-620, 390), (620, 390))):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{i}", 70, 70, 820), *WALNUT), x=lx, y=ly, z=0))
    # Lower walnut shelf at z=220..260
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1240, 780, 40), *WALNUT), z=220))
    # Heavy walnut top at z=820..880
    parts.append(s3d.at(s3d.material(s3d.box("walnut_top", 1400, 950, 60), *WALNUT), z=820))
    # Ivory apron skirt under top at z=740..820
    parts.append(s3d.at(s3d.material(s3d.box("apron_front", 1240, 30, 80), *IVORY), y=-390, z=740))
    parts.append(s3d.at(s3d.material(s3d.box("apron_back", 1240, 30, 80), *IVORY), y=390, z=740))
    # Rear tool rack uprights + crossbar at z=880..1400
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_l", 40, 40, 520), *WALNUT), x=-560, y=420, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("rack_post_r", 40, 40, 520), *WALNUT), x=560, y=420, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", 1160, 36, 40), *WALNUT), y=420, z=1360))
    # Hanging steel tools on rack
    for i, tx in enumerate((-320, -120, 80, 280)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tool_{i}", 24, 16, 220), *STEEL), x=tx, y=400, z=1120))
    # Anvil on left: dark base + ivory horned top at z=880..1120
    parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 320, 240, 100), *DARK), x=-420, y=-60, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("anvil_face", 360, 220, 140), *IVORY), x=-420, y=-60, z=980))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cone("anvil_horn", 140, 260, d2=20), *IVORY), x=-240, y=-60, z=1050, ry=90))
    # Clamped vise on right front: jaw blocks + screw handle
    parts.append(s3d.at(s3d.material(s3d.box("vise_fixed_jaw", 220, 120, 160), *DARK), x=480, y=-340, z=880))
    parts.append(s3d.at(s3d.material(s3d.box("vise_moving_jaw", 220, 60, 140), *STEEL), x=480, y=-460, z=880))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 36, 180), *STEEL), x=480, y=-490, z=950, rx=90))
    return s3d.assembly("c12_ivory_repair_bench", *parts)
