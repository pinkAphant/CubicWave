"""Translucent bar ashtray with glowing neon base ring and four cigarette notches."""
import sand3d as s3d

PLASTIC = ("plastic", "#242830")
NEON = ("light", "#ff44cc")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(s3d.material(s3d.cylinder("neon_base_ring", 136, 10), *NEON), z=0)
        tray_outer = s3d.at(s3d.material(s3d.cylinder("tray_outer", 136, 34), *PLASTIC), z=10)
        tray_cav = s3d.at(s3d.cylinder("tray_cavity", 112, 28), z=16)
        tray = s3d.cut(tray_outer, tray_cav)

    parts = [base_ring, tray]
    for i, (x, y) in enumerate(((0, 60), (0, -60), (60, 0), (-60, 0))):
        parts.append(s3d.at(s3d.material(s3d.box(f"cig_notch_{i}", 14, 14, 14), *PLASTIC), x=x, y=y, z=30))
    return s3d.assembly("ashtray_neon_rimmed", *parts)
