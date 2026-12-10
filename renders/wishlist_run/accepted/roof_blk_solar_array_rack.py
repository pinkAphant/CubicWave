"""Rooftop industrial matte_black solar array rack seated at z=0: matte black (#22252a) and brushed aluminum (#c4cbd1) tilted dual-panel rooftop solar array on ballasted aluminum strut rack. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BLACK = ("painted_metal", "#22252A")
ALU = ("aluminium", "#C4CBD1")
CELL = ("glass", "#182A42")


def build():
    parts = []
    for sx in (-420, 420):
        for sy in (-620, 620):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}_{sy}", 60, 60, 260), *ALU), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_deck", 950, 1400, 40), *BLACK), z=260))
    for sy in (-340, 340):
        parts.append(s3d.at(s3d.material(s3d.box(f"panel_{sy}", 880, 620, 44), *BLACK), y=sy, z=300, rx=-22))
        parts.append(s3d.at(s3d.material(s3d.box(f"cells_{sy}", 820, 560, 12), *CELL), y=sy, z=342, rx=-22))
    return s3d.assembly("roof_blk_solar_array_rack", *parts)
