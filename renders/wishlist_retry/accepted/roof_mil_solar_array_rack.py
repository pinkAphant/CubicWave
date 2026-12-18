"""Rooftop industrial military_od solar array rack seated at z=0: olive drab (#4e5d3c) and gunmetal (#3a3f45) tilted dual-panel rooftop solar array on ballasted aluminum strut rack. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
CELL = ("glass", "#1E2A38")
ALU = ("aluminium", "#9AA0A6")

W, D, H = 950, 1400, 2000


def build():
    parts = []
    # Ballasted concrete/steel base plinth at z=0
    parts.append(s3d.material(s3d.box("ballast_plinth", W, D, 120), *GUNMETAL))
    # Twin vertical strut columns
    for sx in (-380, 380):
        for sy in (-520, 520):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}_{sy}", 60, 60, 1880), *ALU), x=sx, y=sy, z=120))
    # Cross braces
    for sy in (-520, 520):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{sy}", 760, 40, 40), *GUNMETAL), y=sy, z=1000))
    # Tilted dual solar panel decks (z=1100..2000)
    for sx in (-235, 235):
        parts.append(s3d.at(s3d.material(s3d.box(f"panel_{sx}", 440, 1320, 40), *CELL), x=sx, z=1560, rx=-22))
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_{sx}", 460, 1340, 24), *OLIVE), x=sx, z=1540, rx=-22))
    return s3d.assembly("roof_mil_solar_array_rack", *parts)
