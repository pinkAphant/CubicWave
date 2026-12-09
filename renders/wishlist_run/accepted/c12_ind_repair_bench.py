"""Rust C12 industrial skin repair bench seated at z=0: safety orange and dark slate heavy repair bench with anvil horn, tool rack, and clamped vise."""
import sand3d as s3d

ORANGE = ("painted_metal", "#F06418")
SLATE = ("painted_metal", "#2F353B")
STEEL = ("steel", "#4A5058")
BIRCH = ("birch", "#C89B62")
CHROME = ("chrome", "#D4DAE0")


def build():
    parts = []
    # Four heavy steel legs (60x60x820)
    for lx in (-620, 620):
        for ly in (-390, 390):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{lx}_{ly}", 60, 60, 820), *STEEL), x=lx, y=ly, z=0))
    # Lower shelf (1300 x 840 x 40 at z=220)
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1300, 840, 40), *SLATE), z=220))
    # Thick birch worktop (1400 x 900 x 80 at z=820..900)
    parts.append(s3d.at(s3d.material(s3d.box("birch_worktop", 1400, 900, 80), *BIRCH), z=820))
    # Rear tool rack uprights + shelf (z=900..1400)
    for rx in (-620, 620):
        parts.append(s3d.at(s3d.material(s3d.box(f"rack_post_{rx}", 50, 50, 500), *ORANGE), x=rx, y=410, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("rack_shelf", 1240, 120, 40), *ORANGE), y=410, z=1220))
    parts.append(s3d.at(s3d.material(s3d.box("rack_back_rail", 1240, 40, 60), *ORANGE), y=430, z=1340))
    # Anvil horn on left (-x)
    parts.append(s3d.at(s3d.material(s3d.box("anvil_base", 260, 220, 120), *STEEL), x=-480, y=-120, z=900))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("anvil_horn", 120, 220), *STEEL), x=-480, y=-120, z=1020))
    # Clamped vise on right (+x)
    parts.append(s3d.at(s3d.material(s3d.box("vise_base", 220, 220, 140), *ORANGE), x=520, y=-220, z=900))
    parts.append(s3d.at(s3d.material(s3d.box("vise_jaw", 200, 80, 120), *SLATE), x=520, y=-340, z=1040))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("vise_screw", 36, 160), *CHROME), x=520, y=-420, z=1080, rx=90))
    return s3d.assembly("c12_ind_repair_bench", *parts)
