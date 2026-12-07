"""Weathered horizontal chest deep-freezer with hinged top lid and side compressor vent (1280x680x880 mm)."""
import sand3d as s3d

WHITE = ("painted_metal", "#CFCBC0")
RUST = ("steel", "#704228")
HANDLE = ("plastic", "#2A2D32")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("chest_body", 1280, 680, 795), *WHITE))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("top_lid", 1292, 692, 85), *WHITE), 14), z=795))
    parts.append(s3d.at(s3d.material(s3d.box("lid_handle", 220, 42, 34), *HANDLE), y=-358, z=815))
    parts.append(s3d.at(s3d.material(s3d.box("vent_grille", 16, 260, 240), *RUST), x=644, z=90))
    parts.append(s3d.at(s3d.material(s3d.box("rust_base", 1286, 686, 85), *RUST), z=0))
    asm = s3d.assembly("rusted_fridge_chest_freezer", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
