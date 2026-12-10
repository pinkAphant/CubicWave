"""Tarred concrete and galvanized trim tilted dual-panel rooftop solar array on ballasted aluminum strut rack."""
import sand3d as s3d

TAR = ("concrete", "#525457")
GALV = ("brushed_steel", "#A8B0B6")
CELL = ("glass", "#1E2E42")


def build():
    parts = []
    # Ballasted concrete curb base seated at z=0
    parts.append(s3d.material(s3d.box("curb_base", 950, 1400, 120), *TAR))
    # Galvanized strut rack rails
    for sx in (-380, 380):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 44, 44, 260), *GALV), x=sx, y=-480, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 44, 44, 520), *GALV), x=sx, y=480, z=120))
    # Tilted dual-panel solar array
    parts.append(s3d.at(s3d.material(s3d.box("solar_frame", 920, 1320, 48), *GALV), z=320, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("solar_cells", 860, 1260, 20), *CELL), z=360, rx=-18)
    )
    asm = s3d.assembly("roof_tar_solar_array_rack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
