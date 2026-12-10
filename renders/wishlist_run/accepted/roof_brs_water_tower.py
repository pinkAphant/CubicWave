"""Rooftop industrial brass_heritage water tower seated at z=0: aged brass (#b88f38) and cast iron (#2b2d30) elevated rooftop wooden-stave water tower on braced steel legs with conical cap. Use `s3d.facets(8)` for curved solids and keep all parts grounded cleanly at z=0."""
import sand3d as s3d

BRASS = ("brass", "#B88F38")
IRON = ("steel", "#2B2D30")
WOOD = ("walnut", "#6E4A2E")


def build():
    parts = []
    with s3d.facets(8):
        for i, (lx, ly) in enumerate(((-420, -420), (420, -420), (-420, 420), (420, 420))):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{i}", 90, 90, 1200), *IRON), x=lx, y=ly, z=0))
        parts.append(s3d.at(s3d.material(s3d.box("tank_deck", 1120, 1120, 80), *IRON), z=1200))
        parts.append(s3d.at(s3d.material(s3d.cylinder("stave_tank", 1040, 860), *WOOD), z=1280))
        for i, bz in enumerate((1480, 1920)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tank_band_{i}", 1080, 44), *BRASS), z=bz))
        parts.append(s3d.at(s3d.material(s3d.cone("conical_cap", 1160, 260, d2=60), *BRASS), z=2140))
        parts.append(s3d.at(s3d.material(s3d.cylinder("cap_finial", 60, 120), *BRASS), z=2400))
    return s3d.assembly("roof_brs_water_tower", *parts)
