"""Olive-drab military surplus field radio transceiver with steel roll-bar handles and handset (340x240x215 mm)."""
import sand3d as s3d

OLIVE = ("painted_metal", "#4C583A")
DARK = ("steel", "#2E3236")
METER = ("light", "#98E078")


def build():
    parts = []
    parts.append(s3d.material(s3d.box("case", 320, 220, 195), *OLIVE))
    # Protective front steel roll-bars on left & right
    for sx in (-145, 145):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_v_{sx}", 18, 18, 175), *DARK), x=sx, y=-124, z=10))
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_t_{sx}", 18, 34, 18), *DARK), x=sx, y=-114, z=172))
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_b_{sx}", 18, 34, 18), *DARK), x=sx, y=-114, z=10))
    parts.append(s3d.at(s3d.material(s3d.box("freq_dial", 95, 10, 42), *METER), x=-40, y=-112, z=120))
    with s3d.facets(12):
        for kx in (-85, -20, 45, 95):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"knob_{kx}", 28, 22), *DARK), x=kx, y=-116, z=58, rx=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("ant_mount", 32, 34), *DARK), x=110, y=55, z=195))
    asm = s3d.assembly("cb_radio_military_field", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
