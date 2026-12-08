"""Weighted five-slot silicone desk cable organizer block."""
import sand3d as s3d

RUBBER = ("rubber", "#3A3E46")


def build():
    block = s3d.at(s3d.material(s3d.box("silicone_block", 108, 28, 18), *RUBBER), z=0)
    cuts = []
    for i in range(5):
        x = -40 + i * 20
        cuts.append(s3d.at(s3d.box(f"u_notch_{i}", 10, 20, 12), x=x, y=-4, z=6))
    block = s3d.cut(block, *cuts)
    return s3d.assembly("cable_clip_5slot_silicone", block)
