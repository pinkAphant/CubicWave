"""Vice City C12 art_deco_gold carport canopy seated at z=0: cream travertine and brushed brass cantilevered retro carport with angled steel posts."""
import sand3d as s3d

TRAVERTINE = ("concrete", "#EBE1CE")
BRASS = ("brass", "#D4A843")
STEEL = ("steel", "#3A4048")


def build():
    parts = []
    # Two angled steel posts at rear (y=+960)
    for sx in (-820, 820):
        parts.append(s3d.material(s3d.at(s3d.box(f"canopy_post_{sx}", 90, 90, 2260), x=sx, y=960, z=0), *STEEL))
    # Rear cross beam
    parts.append(s3d.material(s3d.at(s3d.box("canopy_rear_beam", 1720, 100, 120), y=960, z=2140), *STEEL))
    # Cream travertine canopy slab with brass edge trim
    parts.append(s3d.material(s3d.at(s3d.box("canopy_slab", 1800, 2200, 140), z=2260), *TRAVERTINE))
    parts.append(s3d.material(s3d.at(s3d.box("canopy_brass_trim", 1800, 2200, 30), z=2250), *BRASS))
    # Brass fascia band under the front edge
    parts.append(s3d.material(s3d.at(s3d.box("canopy_fascia", 1800, 40, 120), y=-1080, z=2240), *BRASS))
    return s3d.assembly("vice_deco_carport_canopy", *parts)
