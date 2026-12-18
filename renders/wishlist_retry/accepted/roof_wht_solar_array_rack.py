"""Rooftop industrial clean_white solar array rack seated at z=0: enamel white (#e6eaee) and sky blue (#4a90c2) tilted dual-panel rooftop solar array on ballasted aluminum strut rack. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
ALU = ("aluminium", "#B8C2CC")
STEEL = ("steel", "#454B54")


def build():
    parts = []
    # Ballasted aluminum strut rack seated at z=0
    for sx in (-420, 420):
        for sy in (-820, 0, 820):
            parts.append(s3d.at(s3d.material(s3d.box(f"strut_{sx}_{sy}", 60, 60, 220), *ALU), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_deck", 950, 2000, 40), *ALU), z=220))

    # Enamel white & sky blue tilted dual-panel solar array
    for px in (-230, 230):
        parts.append(s3d.at(s3d.material(s3d.box(f"panel_{px}", 420, 1860, 44), *BLUE), x=px, z=320, rx=-18))
        parts.append(s3d.at(s3d.material(s3d.box(f"panel_frame_{px}", 440, 1880, 24), *WHITE), x=px, z=300, rx=-18))

    return s3d.assembly("roof_wht_solar_array_rack", *parts)
