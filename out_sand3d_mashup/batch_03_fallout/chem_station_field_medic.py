"""Folding olive military field-medic apothecary table (1340x680x1520mm)."""
import sand3d as s3d

BENCH = ("painted_metal", "#4B583E")
ACCENT = ("painted_metal", "#8A8D84")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F2F6")
CHEM = ("light", "#5EFF9A")
COPPER = ("copper", "#C0723C")


def build():
    parts = []
    for lx in (-622, 622):
        for ly in (-292, 292):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 56, 56, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1240, 580, 36), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1340, 680, 54), *BENCH), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 1340, 36, 460), *ACCENT), y=322, z=934))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_kettle", 280, 380), *COPPER), x=-430, y=60, z=934))
        parts.append(s3d.at(s3d.material(s3d.dome("boiler_dome", 280, 130), *COPPER), x=-430, y=60, z=1314))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 620), *ACCENT), x=490, y=80, z=256))
        for i, fx in enumerate((-120, 20, 160), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 96, 220), *GLASS), x=fx, y=-40, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 74, 120), *CHEM), x=fx, y=-40, z=944))
    return s3d.assembly("chem_station_field_medic", *parts)
