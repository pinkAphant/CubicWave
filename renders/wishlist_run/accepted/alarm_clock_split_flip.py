"""Mechanical split-flap bedside clock in orange painted metal."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E66A24")
BLACK = ("plastic", "#24262A")
WHITE = ("plastic", "#F2F4F6")


def build():
    parts = []
    # Rounded orange casing seated at z=0
    with s3d.facets(16):
        for sx in (-62, 62):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"foot_{sx}", 22, 12), *ORANGE), x=sx, y=0, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("clock_body", 178, 76, 86), *ORANGE), z=12))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_l", 34, 18), *ORANGE), x=-56, z=98))
        parts.append(s3d.at(s3d.material(s3d.cylinder("bell_r", 34, 18), *ORANGE), x=56, z=98))

    # Twin black flip-number tile blocks with white number bars
    for sx in (-42, 42):
        parts.append(s3d.at(s3d.material(s3d.box(f"flip_block_{sx}", 68, 14, 56), *BLACK), x=sx, y=-42, z=26))
        parts.append(s3d.at(s3d.material(s3d.box(f"flip_num_{sx}", 42, 10, 24), *WHITE), x=sx, y=-46, z=42))

    return s3d.assembly("alarm_clock_split_flip", *parts)
