"""Neon-underlit beachfront concrete-and-wood lounge bench (2040x680x500mm)."""
import sand3d as s3d

PRI = ("concrete", "#DCD6CA")
SEC = ("oak", "#9C6644")
ACC = ("light", "#FF42A8")


def build():
    parts = []
    # Beachfront concrete bench with glowing neon under-strip and timber slats
    parts.append(s3d.at(s3d.material(s3d.box("block_1", 300, 620, 340), *PRI), x=-760))
    parts.append(s3d.at(s3d.material(s3d.box("block_2", 300, 620, 340), *PRI), x=760))
    parts.append(s3d.at(s3d.material(s3d.box("neon_rail_3", 1560, 420, 44), *ACC), z=300))
    parts.append(s3d.at(s3d.material(s3d.box("slab_4", 2040, 680, 90), *PRI), z=344))
    parts.append(s3d.at(s3d.material(s3d.box("slat_5", 1920, 96, 36), *SEC), y=-220, z=434))
    parts.append(s3d.at(s3d.material(s3d.box("slat_6", 1920, 96, 36), *SEC), y=-110, z=434))
    parts.append(s3d.at(s3d.material(s3d.box("slat_7", 1920, 96, 36), *SEC), z=434))
    parts.append(s3d.at(s3d.material(s3d.box("slat_8", 1920, 96, 36), *SEC), y=110, z=434))
    parts.append(s3d.at(s3d.material(s3d.box("slat_9", 1920, 96, 36), *SEC), y=220, z=434))
    return s3d.assembly("boardwalk_bench_neon_lounge", *parts)
