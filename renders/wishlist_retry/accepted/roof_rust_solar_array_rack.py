"""Rooftop industrial rusted_ind solar array rack seated at z=0: weathered rust (#8a432b) and slate gray (#4f565e) tilted dual-panel rooftop solar array on ballasted aluminum strut rack. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

RUST = ("steel", "#8A432B")
SLATE = ("steel", "#4F565E")
ALU = ("aluminium", "#9AA2AA")
CELL = ("glass", "#1E2A38")


def build():
    parts = []
    # Ballasted concrete/steel strut rack seated at z=0
    for sx in (-420, 420):
        for sy in (-580, 580):
            parts.append(s3d.at(s3d.material(s3d.box(f"ballast_{sx}_{sy}", 140, 140, 120), *RUST), x=sx, y=sy, z=0))
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_f_{sx}", 56, 56, 260), *ALU), x=sx, y=-580, z=120))
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_b_{sx}", 56, 56, 520), *ALU), x=sx, y=580, z=120))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rail_f", 950, 48, 48), *ALU), y=-580, z=340))
    parts.append(s3d.at(s3d.material(s3d.box("cross_rail_b", 950, 48, 48), *ALU), y=580, z=600))

    # Tilted dual solar panel array (18 deg pitch)
    with s3d.facets(8):
        for px in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"panel_frame_{px}", 440, 1320, 44), *SLATE), x=px, z=420, rx=18))
            parts.append(s3d.at(s3d.material(s3d.box(f"panel_cells_{px}", 400, 1260, 16), *CELL), x=px, z=458, rx=18))

    return s3d.assembly("roof_rust_solar_array_rack", *parts)
