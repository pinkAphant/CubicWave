"""Portable tabletop butane cassette camp stove with enamel body and pan grate (345x280x115 mm)."""
import sand3d as s3d

BODY_BLU = ("painted_metal", "#3A5A78")
BLACK = ("painted_metal", "#24262A")
RED = ("plastic", "#C43228")


def build():
    parts = []
    parts.append(s3d.chamfer(s3d.material(s3d.box("stove_body", 345, 280, 88), *BODY_BLU), 8))
    # Side butane cartridge bay lid
    parts.append(s3d.at(s3d.material(s3d.box("bay_lid", 88, 255, 8), *BLACK), x=122, z=88))
    # Pan support frame & burner crown
    parts.append(s3d.at(s3d.material(s3d.box("pan_frame", 215, 215, 24), *BLACK), x=-42, z=88))
    with s3d.facets(16):
        parts.append(s3d.at(s3d.material(s3d.cylinder("burner", 86, 22), *BLACK), x=-42, z=88))
        parts.append(s3d.at(s3d.material(s3d.cylinder("piezo_dial", 36, 24), *RED), x=120, y=-146, z=44, rx=90))
    asm = s3d.assembly("camping_stove_butane_cassette", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
