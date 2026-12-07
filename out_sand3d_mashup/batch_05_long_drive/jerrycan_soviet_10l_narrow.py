"""Tall narrow Soviet-style 10L olive steel spare fuel canister (280x115x420 mm)."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C5838")
RUST = ("steel", "#6E4229")
BRASS = ("brass", "#B58E43")


def build():
    parts = []
    body = s3d.chamfer(s3d.material(s3d.box("narrow_body", 280, 115, 340), *OLIVE), 10)
    parts.append(body)
    # Horizontal strengthening beads
    for bz in (95, 235):
        parts.append(s3d.at(s3d.material(s3d.box(f"bead_{bz}", 286, 121, 14), *RUST), z=bz))
    # Single stamped U-handle
    parts.append(s3d.at(s3d.material(s3d.box("handle_l", 18, 34, 65), *OLIVE), x=-95, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("handle_r", 18, 34, 65), *OLIVE), x=25, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("handle_top", 138, 34, 18), *OLIVE), x=-35, z=402))
    # Threaded brass cap on angled neck
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("filler_neck", 42, 46), *RUST), x=95, z=336, ry=20))
        parts.append(s3d.at(s3d.material(s3d.cylinder("brass_cap", 50, 22), *BRASS), x=108, z=374, ry=20))
    asm = s3d.assembly("jerrycan_soviet_10l_narrow", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
