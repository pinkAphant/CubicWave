"""Rooftop industrial clean_white water tower seated at z=0."""
import sand3d as s3d

WHITE = ("painted_metal", "#E6EAEE")
BLUE = ("painted_metal", "#4A90C2")
STEEL = ("steel", "#343A40")


def build():
    parts = []
    with s3d.facets(8):
        # 4 braced steel legs at z=0..1100
        for i, (lx, ly) in enumerate(((-420, -420), (420, -420), (-420, 420), (420, 420))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 90, 90, 1100), *STEEL), x=lx, y=ly, z=0))
        # Cross braces
        parts.append(s3d.at(s3d.material(s3d.box("brace_f", 840, 40, 40), *STEEL), y=-420, z=520))
        parts.append(s3d.at(s3d.material(s3d.box("brace_b", 840, 40, 40), *STEEL), y=420, z=520))
        parts.append(s3d.at(s3d.material(s3d.box("brace_l", 40, 840, 40), *STEEL), x=-420, z=520))
        parts.append(s3d.at(s3d.material(s3d.box("brace_r", 40, 840, 40), *STEEL), x=420, z=520))

        # Enamel white tank drum (d=1100, z=1100..2000)
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_drum", 1100, 900), *WHITE), z=1100))
        # Sky blue horizontal band
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_band", 1120, 160), *BLUE), z=1460))
        # Conical cap (z=2000..2400)
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cap", 1160, 400, d2=80), *BLUE), z=2000))

    return s3d.assembly("roof_wht_water_tower", *parts)
