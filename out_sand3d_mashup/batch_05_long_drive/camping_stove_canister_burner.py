"""Compact backpacking single-burner camp stove mounted on a green screw-on propane cylinder (135x135x275 mm)."""
import sand3d as s3d

CAN_GRN = ("painted_metal", "#2E6E46")
BRASS = ("brass", "#C49A42")
STEEL = ("brushed_steel", "#A6ACB2")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("propane_can", 104, 175), *CAN_GRN))
        parts.append(s3d.at(s3d.material(s3d.cone("can_dome", 104, 28, d2=36), *CAN_GRN), z=175))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valve_body", 34, 42), *BRASS), z=202))
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner_head", 56, 26), *STEEL), z=242))
    # 4 folding pot support prongs
    for ang in (0, 90, 180, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"prong_{ang}", 55, 8, 28), *STEEL), x=38, z=246, rz=ang))
    parts.append(s3d.at(s3d.material(s3d.box("knob", 44, 14, 14), *BRASS), x=38, z=220))
    asm = s3d.assembly("camping_stove_canister_burner", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
