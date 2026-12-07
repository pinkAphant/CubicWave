"""Vintage 1960s mechanical slotted-rail bumper jack with stamped base plate and lift hook (240x220x860 mm)."""
import sand3d as s3d

STEEL = ("steel", "#686D72")
RUST = ("steel", "#72442A")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("stamped_base", 220, 180, 18), *RUST))
    parts.append(s3d.at(s3d.material(s3d.box("slotted_rail", 44, 34, 840), *STEEL), z=18))
    # Ratchet lift mechanism & protruding bumper hook
    parts.append(s3d.at(s3d.material(s3d.box("ratchet_box", 74, 82, 135), *RUST), z=340))
    parts.append(s3d.at(s3d.material(s3d.box("bumper_hook", 56, 125, 34), *STEEL), y=-88, z=360))
    asm = s3d.assembly("garage_jack_vintage_bumper", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
