"""Rooftop industrial neon_cyber water tower seated at z=0."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#1E2026")
AMBER = ("painted_metal", "#FF7B00")
STEEL = ("steel", "#3A3F47")


def build():
    parts = []
    with s3d.facets(8):
        # 4 braced steel legs at z=0..1200
        for i, (lx, ly) in enumerate(((-420, -420), (420, -420), (-420, 420), (420, 420))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 90, 90, 1200), *STEEL), x=lx, y=ly, z=0))
        # Cross braces
        parts.append(s3d.at(s3d.material(s3d.box("brace_f", 840, 40, 40), *STEEL), y=-420, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_b", 840, 40, 40), *STEEL), y=420, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_l", 40, 840, 40), *STEEL), x=-420, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_r", 40, 840, 40), *STEEL), x=420, z=600))
        # Octagonal tank drum (z=1200..2000)
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_drum", 1100, 800), *CHARCOAL), z=1200))
        # Amber warning band
        parts.append(s3d.at(s3d.material(s3d.cylinder("amber_band", 1140, 120), *AMBER), z=1540))
        # Conical cap (z=2000..2400)
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cap", 1180, 400, d2=80), *AMBER), z=2000))
    return s3d.assembly("roof_cyb_water_tower", *parts)
