"""Corrugated steel desert pump-house shack with louvered intake vent and tall exhaust stack (1850x1850x2850 mm)."""
import sand3d as s3d

GALV = ("brushed_steel", "#90969C")
DARK = ("steel", "#3A3E44")
CONCRETE = ("concrete", "#9A968C")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("pad", 1850, 1850, 120), *CONCRETE))
    parts.append(s3d.at(s3d.material(s3d.box("box_body", 1680, 1680, 1880), *GALV), z=120))
    parts.append(s3d.at(s3d.material(s3d.box("roof", 1840, 1840, 42), *DARK), z=2000, rx=-4))
    # Steel service door + louvered intake grille
    parts.append(s3d.at(s3d.material(s3d.box("door", 780, 38, 1680), *DARK), x=-240, y=-846, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("louver", 520, 32, 460), *DARK), x=480, y=-846, z=1180))
    with s3d.facets(14):
        parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 125, 860), *DARK), x=460, y=420, z=1980))
        parts.append(s3d.at(s3d.material(s3d.cylinder("muffler", 210, 380), *DARK), x=460, y=420, z=2260))
    asm = s3d.assembly("corrugated_shack_pumphouse", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
