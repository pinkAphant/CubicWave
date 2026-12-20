"""Translucent bar ashtray with glowing neon base ring and four cigarette notches."""
import sand3d as s3d

DARK_PLASTIC = ("plastic", "#242830")
NEON_PINK = ("light", "#ff44cc")


def build():
    with s3d.facets(12):
        base_ring = s3d.at(
            s3d.material(s3d.cylinder("neon_base_ring", 136, 10), *NEON_PINK),
            z=0,
        )
        tray_outer = s3d.at(
            s3d.material(s3d.cylinder("tray_outer", 130, 34), *DARK_PLASTIC),
            z=10,
        )
        tray_cavity = s3d.at(
            s3d.cylinder("tray_cavity", 106, 26),
            z=18,
        )
        tray_bowl = s3d.cut(tray_outer, tray_cavity)

    # Four cigarette notches cut into the rim
    notches = []
    for i, (nx, ny) in enumerate([(0, 58), (0, -58), (58, 0), (-58, 0)]):
        notch = s3d.at(
            s3d.box(f"cig_notch_{i}", 14, 24, 16),
            x=nx,
            y=ny,
            z=28,
        )
        notches.append(notch)
    tray_bowl = s3d.cut(tray_bowl, *notches)

    return s3d.assembly("ashtray_neon_rimmed", base_ring, tray_bowl)
