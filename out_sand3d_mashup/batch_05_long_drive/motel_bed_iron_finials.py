"""Rusted black cast-iron boarding-house bed with vertical spindles and brass ball finials (1380x2040x1180 mm)."""
import sand3d as s3d

IRON = ("steel", "#2E3034")
BRASS = ("brass", "#C69E44")
MAT = ("fabric", "#C4B9A2")


def build():
    parts = []
    for sx in (-665, 665):
        parts.append(s3d.at(s3d.material(s3d.box(f"hp_{sx}", 46, 46, 1120), *IRON), x=sx, y=995, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"fp_{sx}", 46, 46, 820), *IRON), x=sx, y=-995, z=0))
        with s3d.facets(14):
            parts.append(s3d.at(s3d.material(s3d.sphere(f"hf_{sx}", 76), *BRASS), x=sx, y=995, z=1110))
            parts.append(s3d.at(s3d.material(s3d.sphere(f"ff_{sx}", 76), *BRASS), x=sx, y=-995, z=810))
    parts.append(s3d.at(s3d.material(s3d.box("h_rail", 1360, 42, 42), *IRON), y=995, z=1040))
    parts.append(s3d.at(s3d.material(s3d.box("f_rail", 1360, 42, 42), *IRON), y=-995, z=740))
    for bx in range(-480, 481, 160):
        parts.append(s3d.at(s3d.material(s3d.box(f"sp_{bx}", 16, 16, 680), *IRON), x=bx, y=995, z=360))
    parts.append(s3d.at(s3d.material(s3d.box("frame", 1340, 1980, 56), *IRON), z=330))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("mattress", 1300, 1920, 210), *MAT), 26), z=386))
    asm = s3d.assembly("motel_bed_iron_finials", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
