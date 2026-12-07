"""Compact 1L DOT-4 amber brake fluid bottle with safety cap (92x92x225 mm)."""
import sand3d as s3d

BOTTLE = ("plastic", "#C98B2B")
CAP = ("plastic", "#202226")
RING = ("plastic", "#C93228")


def build():
    parts = []
    with s3d.facets(18):
        parts.append(s3d.material(s3d.cylinder("body", 92, 155), *BOTTLE))
        parts.append(s3d.at(s3d.material(s3d.cone("shoulder", 92, 36, d2=38), *BOTTLE), z=155))
        parts.append(s3d.at(s3d.material(s3d.cylinder("tamper_ring", 42, 8), *RING), z=190))
        parts.append(s3d.at(s3d.material(s3d.cylinder("safety_cap", 44, 28), *CAP), z=197))
    asm = s3d.assembly("coolant_jug_brake_fluid_1l", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
