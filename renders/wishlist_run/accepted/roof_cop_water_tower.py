"""Rooftop industrial copper_patina water tower seated at z=0: verdigris copper (#499b88) and bronze (#7a5430) elevated rooftop wooden-stave water tower on braced steel legs with conical cap. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

COPPER = ("copper", "#499B88")
BRONZE = ("copper", "#7A5430")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-420, -420), (420, -420), (-420, 420), (420, 420))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 90, 90, 1200), *STEEL), x=lx, y=ly, z=0))
        # Cross braces
        parts.append(s3d.at(s3d.material(s3d.box("brace_f", 840, 40, 40), *STEEL), y=-420, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_b", 840, 40, 40), *STEEL), y=420, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_l", 40, 840, 40), *STEEL), x=-420, z=600))
        parts.append(s3d.at(s3d.material(s3d.box("brace_r", 40, 840, 40), *STEEL), x=420, z=600))
        # Tank deck
        parts.append(s3d.at(s3d.material(s3d.box("tank_deck", 1120, 1120, 60), *STEEL), z=1200))
        # Octagonal stave tank
        parts.append(s3d.at(s3d.material(s3d.cylinder("tank_body", 1040, 860), *COPPER), z=1260))
        # Hoop bands
        for hz in (1380, 1680, 1980):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hoop_{hz}", 1080, 40), *BRONZE), z=hz))
        # Conical cap
        parts.append(s3d.at(s3d.material(s3d.cone("tank_cap", 1140, 280, d2=80), *BRONZE), z=2120))
    return s3d.assembly("roof_cop_water_tower", *parts)
