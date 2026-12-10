"""Shenmue harbor_tin cafe patio set seated at z=0: corrugated galvanized tin and painted teal wood."""
import sand3d as s3d

TIN = ("brushed_steel", "#8C969E")
TEAL = ("painted_metal", "#3B7A75")
WOOD = ("oak", "#8A623C")
LEAF = ("leaf", "#3E7A46")
POT = ("ceramic", "#A65E44")


def build():
    parts = []
    # Slatted pergola post + overhead tin shade canopy
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pergola_post", 90, 1600), *WOOD), x=-350, y=550, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("pergola_beam", 850, 90, 80), *WOOD), x=0, y=550, z=1520))
    parts.append(s3d.at(s3d.material(s3d.box("tin_canopy", 850, 700, 24), *TIN), x=0, y=250, z=1576))

    # Low bench with teal slatted seat and backrest
    parts.append(s3d.at(s3d.material(s3d.box("bench_seat", 760, 380, 44), *TEAL), x=0, y=320, z=380))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_l", 60, 320, 380), *WOOD), x=-320, y=320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_r", 60, 320, 380), *WOOD), x=320, y=320, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("bench_back", 760, 40, 380), *TEAL), x=0, y=490, z=424))

    # Potted shrub beside the bench
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("shrub_pot", 240, 260), *POT), x=320, y=-320, z=0))
        parts.append(s3d.at(s3d.material(s3d.sphere("shrub_leaf", 320), *LEAF), x=320, y=-320, z=220))

    return s3d.assembly("shenmue_harbor_cafe_patio_set", *parts)
