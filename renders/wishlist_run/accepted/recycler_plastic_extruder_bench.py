"""Wasteland plastic-shred extruder bench with hopper, heated barrel, and die nozzle."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
ALU = ("aluminium", "#A2A8AE")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Steel frame table (1350 x 520 x 760)
    for lx in (-635, 635):
        for ly in (-220, 220):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 40, 40, 760), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1270, 440, 24), *STEEL), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1350, 520, 40), *STEEL), z=760))

    # Conical aluminium pellet hopper on left
    with s3d.facets(12):
        hopper = s3d.at(s3d.material(s3d.cone("pellet_hopper", 240, 260, d2=60), *ALU), x=-420, z=620)
        parts.append(hopper)

    # Horizontal heated barrel with 3 brass band heaters
    with s3d.facets(12):
        barrel = s3d.at(s3d.material(s3d.cylinder("heated_barrel", 140, 680), *STEEL), x=-220, y=0, z=810, ry=90)
        parts.append(barrel)
        for i, bx in enumerate((-80, 80, 240)):
            band = s3d.at(s3d.material(s3d.cylinder(f"heater_band_{i}", 160, 36), *BRASS), x=bx, y=0, z=810, ry=90)
            parts.append(band)

    # Front filament die nozzle
    with s3d.facets(8):
        nozzle = s3d.at(s3d.material(s3d.cone("filament_die", 60, 80, d2=20), *BRASS), x=460, y=0, z=810, ry=90)
        parts.append(nozzle)

    return s3d.assembly("recycler_plastic_extruder_bench", *parts)
