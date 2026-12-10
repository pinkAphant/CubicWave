"""Rooftop industrial rusted_ind solar array rack seated at z=0: weathered rust (#8a432b) and slate gray (#4f565e) tilted dual-panel rooftop solar array on ballasted aluminum strut rack. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
ALU = ("aluminium", "#9AA2AA")
CELL = ("glass", "#1E2834")

W, D, H = 950, 1400, 2000


def build():
    parts = []
    # Ballasted concrete/steel base skids at z=0
    for sx in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"ballast_{sx}", 180, D, 120), *SLATE), x=sx, z=0))

    # Rear tall strut posts (z=120..1920) + front low posts (z=120..620)
    for sx in (-400, 400):
        parts.append(s3d.at(s3d.material(s3d.box(f"post_rear_{sx}", 70, 70, 1800), *RUST), x=sx, y=560, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"post_front_{sx}", 70, 70, 500), *RUST), x=sx, y=-560, z=120))

    # Tilted dual solar panel frames (z=620..2000)
    for px in (-235, 235):
        frame = s3d.material(s3d.box(f"panel_frame_{px}", 440, 1320, 44), *ALU)
        cells = s3d.material(s3d.box(f"panel_cells_{px}", 400, 1280, 16), *CELL)
        parts.append(s3d.at(frame, x=px, y=0, z=1000, rx=-28))
        parts.append(s3d.at(cells, x=px, y=-10, z=1036, rx=-28))

    # Cross tie bars connecting posts and panels
    for sy in (-560, 560):
        parts.append(s3d.at(s3d.material(s3d.box(f"tie_bar_{sy}", W, 56, 56), *RUST), y=sy, z=560))

    asm = s3d.assembly("roof_rust_solar_array_rack", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
