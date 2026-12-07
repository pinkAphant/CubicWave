"""Brutalist poured-concrete slab & steel-mesh urban bus stop (3500x1580x2500mm)."""
import sand3d as s3d

FRAME = ("concrete", "#9AA0A6")
ACC = ("painted_metal", "#343A40")
LIGHT = ("light", "#F4B400")
GLASS = ("glass", "#D8EFF6")
STEEL = ("steel", "#262A30")
BENCH = ("aluminium", "#B8C2CC")


def build():
    parts = []
    # Shelter structural columns, wind-screen glazing, bench, ad box, and roof
    parts.append(s3d.at(s3d.material(s3d.box("conc_wall_1", 220, 1380, 2320), *FRAME), x=-1680))
    parts.append(s3d.at(s3d.material(s3d.box("conc_wall_2", 220, 1380, 2320), *FRAME), x=1680))
    parts.append(s3d.at(s3d.material(s3d.box("back_wall_3", 3160, 180, 2320), *FRAME), y=630))
    parts.append(s3d.at(s3d.material(s3d.box("roof_slab_4", 3760, 1660, 220), *FRAME), z=2320))
    parts.append(s3d.at(s3d.material(s3d.box("bench_slab_5", 3000, 460, 100), *ACC), y=330, z=400))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_6", 160, 400, 400), *FRAME), x=-800, y=330))
    parts.append(s3d.at(s3d.material(s3d.box("bench_leg_7", 160, 400, 400), *FRAME), x=800, y=330))
    return s3d.assembly("bus_shelter_brutalist_concrete", *parts)
