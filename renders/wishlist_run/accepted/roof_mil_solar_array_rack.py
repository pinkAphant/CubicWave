"""Rooftop industrial military_od solar array rack seated at z=0."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4E5D3C")
GUNMETAL = ("steel", "#3A3F45")
CELL = ("glass", "#1E2E42")
ALU = ("aluminium", "#9AA0A6")


def build():
    parts = []
    # Ballasted aluminum strut rack seated at z=0
    for sx in (-420, 420):
        for sy in (-820, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"ballast_{sx}_{sy}", 110, 110, 120), *GUNMETAL), x=sx, y=sy, z=0))
    for sx in (-420, 420):
        parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}", 60, 1840, 60), *ALU), x=sx, z=120))
    for sy in (-820, 820):
        parts.append(s3d.at(s3d.material(s3d.box(f"cross_{sy}", 900, 60, 60), *ALU), y=sy, z=120))

    # Tilted dual-panel solar array (18 deg tilt)
    with s3d.facets(8):
        for px in (-235, 235):
            parts.append(s3d.at(s3d.material(s3d.box(f"panel_{px}", 440, 1960, 44), *OLIVE), x=px, z=220, rx=18))
            parts.append(s3d.at(s3d.material(s3d.box(f"cells_{px}", 400, 1900, 12), *CELL), x=px, z=260, rx=18))

    return s3d.assembly("roof_mil_solar_array_rack", *parts)
