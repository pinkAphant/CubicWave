"""Pneumatic triple-bellows rubber airbag garage jack with long T-handle and rear wheels (1040x320x820 mm)."""
import sand3d as s3d

RUBBER = ("rubber", "#222426")
BLUE = ("painted_metal", "#2B5A8C")
STEEL = ("brushed_steel", "#969CA2")


def build():
    parts = []
    with s3d.facets(22):
        parts.append(s3d.at(s3d.material(s3d.cylinder("base_disc", 285, 28), *BLUE), y=-140, z=0))
        # Triple stacked pneumatic rubber bellows
        for bz in (28, 122, 216):
            parts.append(s3d.at(s3d.material(s3d.torus(f"bellow_{bz}", 225, 86), *RUBBER), y=-140, z=bz))
        parts.append(s3d.at(s3d.material(s3d.cylinder("top_pad", 215, 24), *BLUE), y=-140, z=308))
        # Rear transport wheels + angled T-handle
        for sx in (-135, 135):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"wheel_{sx}", 95, 34), *RUBBER), x=sx, y=45, z=48, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("handle_shaft", 32, 780), *STEEL), y=30, z=85, rx=-34))
        parts.append(s3d.at(s3d.material(s3d.cylinder("t_grip", 32, 280), *RUBBER), x=-140, y=465, z=735, ry=90))
    asm = s3d.assembly("garage_jack_airbag_pneumatic", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
