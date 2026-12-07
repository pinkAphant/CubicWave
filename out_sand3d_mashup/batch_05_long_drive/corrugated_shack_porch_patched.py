"""Patched wasteland corrugated iron shack with timber porch overhang and mismatched panels (2650x2850x2480 mm)."""
import sand3d as s3d

RUST = ("steel", "#74442A")
GALV = ("brushed_steel", "#92989E")
TEAL = ("painted_metal", "#4C706E")
PINE = ("pine", "#8A6D4A")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("deck", 2560, 2760, 90), *PINE))
    # Main rear room
    parts.append(s3d.at(s3d.material(s3d.box("room_core", 2440, 1820, 2120), *RUST), y=420, z=90))
    # Mismatched welded patch sheets
    parts.append(s3d.at(s3d.material(s3d.box("patch_teal", 1120, 28, 1340), *TEAL), x=580, y=-500, z=140))
    parts.append(s3d.at(s3d.material(s3d.box("door_galv", 820, 36, 1840), *GALV), x=-460, y=-505, z=90))
    # Front porch posts + extended overhanging roof
    for sx in (-1180, 1180):
        parts.append(s3d.at(s3d.material(s3d.box(f"porch_post_{sx}", 105, 105, 2240), *PINE), x=sx, y=-1280, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("roof_main", 2680, 2940, 32), *GALV), z=2320, rx=-6))
    asm = s3d.assembly("corrugated_shack_porch_patched", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
