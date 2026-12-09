"""Fusion desktop RTG generator with 12 radial radiator fins."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
ALU = ("aluminium", "#9EA4AA")
BRASS = ("brass", "#C49A42")
WARN = ("painted_metal", "#D6A828")


def build():
    parts = []
    with s3d.facets(16):
        base = s3d.at(s3d.material(s3d.cylinder("rtg_base", 360, 24), *STEEL), z=0)
        core = s3d.at(s3d.material(s3d.cylinder("rtg_core", 220, 380), *STEEL), z=24)
        warn_band = s3d.at(s3d.material(s3d.cylinder("warning_band", 228, 44), *WARN), z=180)
        cap = s3d.at(s3d.material(s3d.cylinder("rtg_cap", 240, 24), *STEEL), z=404)
        parts.extend([base, core, warn_band, cap])

    for i in range(12):
        fin = s3d.at(
            s3d.material(s3d.box(f"fin_{i}", 64, 14, 340), *ALU),
            x=146,
            z=40,
            rz=i * 30,
        )
        parts.append(fin)

    with s3d.facets(8):
        for i, (lx, ly) in enumerate([(-40, 0), (40, 0), (0, -40), (0, 40)]):
            lug = s3d.at(
                s3d.material(s3d.cylinder(f"lug_{i}", 24, 32), *BRASS),
                x=lx,
                y=ly,
                z=428,
            )
            parts.append(lug)

    return s3d.assembly("fusion_desktop_rtg_gen", *parts)
