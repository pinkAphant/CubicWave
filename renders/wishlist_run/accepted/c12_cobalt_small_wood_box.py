"""Rust C12 cobalt skin small wood box seated at z=0: cobalt blue (#1e4fa3) and brushed steel (#8a929a) compact stash crate with hinged lid, padlock hasp, and slatted sides. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COBALT = ("painted_metal", "#1E4FA3")
STEEL = ("brushed_steel", "#8A929A")
DARK = ("painted_metal", "#23282D")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("crate_floor", 350, 380, 24), *DARK))
    for sx in (-163, 163):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_wall_{sx}", 24, 380, 496), *COBALT), x=sx, z=24))
    for sy in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_wall_{sy}", 302, 24, 496), *COBALT), y=sy, z=24))
    for sy in (-120, 0, 120):
        parts.append(s3d.at(s3d.material(s3d.box(f"front_slat_{sy}", 302, 16, 40), *STEEL), y=-190, z=120 + sy // 4, rx=0))
    parts.append(s3d.at(s3d.material(s3d.box("crate_lid", 350, 380, 30), *COBALT), z=520))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 44, 20, 90), *STEEL), y=-196, z=470))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("padlock_body", 48, 24), *DARK), y=-202, z=430, rx=90))
    return s3d.assembly("c12_cobalt_small_wood_box", *parts)
