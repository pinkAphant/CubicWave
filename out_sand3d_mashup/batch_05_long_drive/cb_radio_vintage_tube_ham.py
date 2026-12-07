"""Vintage 1960s perforated-hood tube CB/ham receiver with large round illuminated tuning dial (380x265x205 mm)."""
import sand3d as s3d

HAM_GRY = ("painted_metal", "#5E646A")
DIAL_GLW = ("light", "#FFE299")
BLACK = ("plastic", "#1E2024")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("chassis", 380, 260, 195), *HAM_GRY))
    # Perforated ventilation ribs on top hood
    for sy in range(-80, 81, 40):
        parts.append(s3d.at(s3d.material(s3d.box(f"vent_{sy}", 310, 14, 8), *BLACK), y=sy, z=195))
    # Large round illuminated analog tuning dial
    with s3d.facets(20):
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_bezel", 118, 16), *BLACK), x=-75, y=-132, z=115, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("dial_glow", 102, 10), *DIAL_GLW), x=-75, y=-136, z=115, rx=90))
        for kx in (45, 115):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{kx}", 34, 24), *BLACK), x=kx, y=-136, z=72, rx=90))
    asm = s3d.assembly("cb_radio_vintage_tube_ham", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
