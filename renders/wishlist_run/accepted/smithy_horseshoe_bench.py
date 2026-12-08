"""Farrier Horseshoe & Hammer Bench 1140x580x840 mm seated at z=0: heavy oak timber workbench with steel leg vise, cross-peen hammer, and horseshoe stack."""
import sand3d as s3d

OAK = ("oak", "#704A2C")
STEEL = ("steel", "#3A4048")
IRON = ("steel", "#2A2E34")


def build():
    parts = []
    # Four heavy oak legs (60 x 60 x 720)
    for lx in (-520, 520):
        for ly in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{lx}_{ly}", 60, 60, 720), *OAK), x=lx, y=ly, z=0))
    # Lower cross stretcher shelf
    parts.append(s3d.at(s3d.material(s3d.box("lower_stretcher", 1040, 480, 36), *OAK), z=180))
    # Thick oak benchtop (1140 x 580 x 48 at z=720..768)
    parts.append(s3d.at(s3d.material(s3d.box("benchtop", 1140, 580, 48), *OAK), z=720))

    # Steel leg vise mounted on front-left corner
    vise_base = s3d.at(s3d.material(s3d.box("vise_base", 180, 160, 120), *STEEL), x=-420, y=-220, z=768)
    vise_jaw = s3d.at(s3d.material(s3d.box("vise_jaw", 180, 44, 140), *STEEL), x=-420, y=-318, z=768)
    parts.extend([vise_base, vise_jaw])

    # Cross-peen hammer lying on benchtop
    hammer_head = s3d.at(s3d.material(s3d.box("hammer_head", 110, 36, 36), *STEEL), x=180, y=60, z=768)
    hammer_handle = s3d.at(s3d.material(s3d.box("hammer_handle", 280, 24, 24), *OAK), x=360, y=60, z=768)
    parts.extend([hammer_head, hammer_handle])

    # Stack of 3 forged horseshoes on right side
    with s3d.facets(8):
        for i in range(3):
            shoe = s3d.at(s3d.material(s3d.torus(f"horseshoe_{i}", 110, 16), *IRON), x=360, y=-120, z=768 + i * 18)
            parts.append(shoe)

    return s3d.assembly("smithy_horseshoe_bench", *parts)
