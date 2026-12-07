"""Roadside motel queen bed with wide wall-panel headboard and twin integrated nightstands (2480x2080x1020 mm)."""
import sand3d as s3d

OAK = ("oak", "#7C5836")
MAT = ("fabric", "#B89A78")
LAMP = ("light", "#FFE6A8")


def build():
    parts = []
    # Wide motel headboard wall panel + twin built-in nightstands
    parts.append(s3d.at(s3d.material(s3d.box("wide_headboard", 2480, 56, 1020), *OAK), y=1010, z=0))
    for nx in (-990, 990):
        parts.append(s3d.at(s3d.material(s3d.box(f"nstand_{nx}", 480, 440, 540), *OAK), x=nx, y=760, z=0))
        with s3d.facets(14):
            parts.append(s3d.at(s3d.material(s3d.cone(f"lamp_{nx}", 220, 180, d2=135), *LAMP), x=nx, y=760, z=650))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"lbase_{nx}", 95, 110), *OAK), x=nx, y=760, z=540))
    # Bed base & mattress
    parts.append(s3d.at(s3d.material(s3d.box("bed_base", 1480, 1960, 260), *OAK), z=0))
    parts.append(s3d.at(s3d.chamfer(s3d.material(s3d.box("mattress", 1500, 1980, 245), *MAT), 26), z=260))
    asm = s3d.assembly("motel_bed_nightstand_wings", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
