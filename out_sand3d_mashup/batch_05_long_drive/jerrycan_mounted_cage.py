"""Rusted 20L jerrycan seated in a bolted steel vehicle carrier cage with lock strap (380x200x495 mm)."""
import sand3d as s3d

RUST_CAN = ("painted_metal", "#7C3B26")
CAGE_STEEL = ("steel", "#3A3E42")
BRASS = ("brass", "#C99A3B")


def build():
    parts = []
    # Welded steel carrier tray and cage rails
    parts.append(s3d.at(s3d.material(s3d.box("cage_tray", 380, 200, 18), *CAGE_STEEL), z=0))
    for cx in (-182, 182):
        for cy in (-92, 92):
            parts.append(s3d.at(s3d.material(s3d.box(f"post_{cx}_{cy}", 16, 16, 360), *CAGE_STEEL), x=cx, y=cy, z=18))
    for rz in (120, 355):
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_f_{rz}", 380, 14, 20), *CAGE_STEEL), y=-93, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_b_{rz}", 380, 14, 20), *CAGE_STEEL), y=93, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_l_{rz}", 14, 200, 20), *CAGE_STEEL), x=-183, z=rz))
        parts.append(s3d.at(s3d.material(s3d.box(f"rail_r_{rz}", 14, 200, 20), *CAGE_STEEL), x=183, z=rz))
    # Jerrycan seated inside tray
    can = s3d.chamfer(s3d.material(s3d.box("can_body", 340, 162, 385), *RUST_CAN), 12)
    parts.append(s3d.at(can, z=18))
    parts.append(s3d.at(s3d.material(s3d.box("can_handle", 175, 76, 18), *RUST_CAN), x=-30, z=458))
    parts.append(s3d.at(s3d.material(s3d.box("can_h_l", 16, 76, 62), *RUST_CAN), x=-110, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("can_h_r", 16, 76, 62), *RUST_CAN), x=50, z=400))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("can_spout", 44, 58), *CAGE_STEEL), x=118, z=398, ry=24))
    # Over-top locking flat-bar strap + brass padlock
    parts.append(s3d.at(s3d.material(s3d.box("lock_strap_top", 44, 204, 12), *CAGE_STEEL), x=-30, z=480))
    parts.append(s3d.at(s3d.material(s3d.box("lock_strap_f", 44, 12, 130), *CAGE_STEEL), x=-30, y=-96, z=358))
    parts.append(s3d.at(s3d.material(s3d.box("padlock", 36, 18, 44), *BRASS), x=-30, y=-108, z=335))
    asm = s3d.assembly("jerrycan_mounted_cage", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
