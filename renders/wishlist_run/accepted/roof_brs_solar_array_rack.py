"""Rooftop industrial brass_heritage solar array rack seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) tilted dual-panel rooftop solar array on ballasted aluminum strut rack. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")
CELL = ("glass", "#182A42")
ALU = ("aluminium", "#9AA2AA")

W, D, H = 950, 1400, 2000


def build():
    parts = []
    # Ballasted cast-iron base skids at z=0
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"skid_{sx}", 120, D, 80), *IRON), x=sx, z=0))
    # Twin vertical brass strut posts
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}", 64, 64, H - 80), *BRASS), x=sx, z=80))
    # Cross braces
    parts.append(s3d.at(s3d.material(s3d.box("cross_brace", W, 48, 48), *BRASS), z=960))
    # Tilted dual-panel solar array frame (top at z=2000)
    parts.append(s3d.at(s3d.material(s3d.box("array_frame", W, 1200, 60), *IRON), z=1940, rx=-18))
    parts.append(s3d.at(s3d.material(s3d.box("array_cells", W - 60, 1140, 24), *CELL), z=1916, rx=-18))
    asm = s3d.assembly("roof_brs_solar_array_rack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
