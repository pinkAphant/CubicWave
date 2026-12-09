"""Rust C12 crimson skin small wood box seated at z=0: crimson (#9e1b24) and weathered brass (#c59b27) compact stash crate with hinged lid, padlock hasp, and slatted sides. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

CRIMSON = ("painted_metal", "#9E1B24")
BRASS = ("brass", "#C59B27")
DARK = ("steel", "#2A2D32")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("crate_floor", 350, 380, 24), *DARK))
    for sx in (-163, 163):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_{sx}", 24, 380, 296), *CRIMSON), x=sx, z=24))
    for sy in (-178, 178):
        parts.append(s3d.at(s3d.material(s3d.box(f"end_{sy}", 302, 24, 296), *CRIMSON), y=sy, z=24))
    for sx in (-163, 163):
        for sy in (-178, 178):
            parts.append(s3d.at(s3d.material(s3d.box(f"corner_{sx}_{sy}", 24, 24, 320), *BRASS), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("hinged_lid", 350, 380, 24), *CRIMSON), z=320))
    parts.append(s3d.at(s3d.material(s3d.box("lid_brass_strap", 40, 380, 12), *BRASS), z=338))
    parts.append(s3d.at(s3d.material(s3d.box("padlock_hasp", 48, 18, 70), *BRASS), y=-191, z=270))
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("padlock_body", 44, 24), *BRASS), y=-190, z=250, rx=90))
    return s3d.assembly("c12_crimson_small_wood_box", *parts)
