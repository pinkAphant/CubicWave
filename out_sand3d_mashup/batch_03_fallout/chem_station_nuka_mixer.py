"""Nuka-World flavor-mixing laboratory and syrup station (1520x740x1860mm)."""
import sand3d as s3d

BENCH = ("painted_metal", "#B42A26")
ACCENT = ("painted_metal", "#E5D9C0")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F2F6")
CHEM = ("light", "#42E8FF")
COPPER = ("copper", "#C0723C")


def build():
    parts = []
    for lx in (-712, 712):
        for ly in (-322, 322):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 56, 56, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1420, 640, 36), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1520, 740, 54), *BENCH), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 1520, 36, 460), *ACCENT), y=352, z=934))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_kettle", 280, 380), *COPPER), x=-520, y=60, z=934))
        parts.append(s3d.at(s3d.material(s3d.dome("boiler_dome", 280, 130), *COPPER), x=-520, y=60, z=1314))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 620), *ACCENT), x=580, y=80, z=256))
        for i, fx in enumerate((-120, 20, 160), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 96, 220), *GLASS), x=fx, y=-40, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 74, 120), *CHEM), x=fx, y=-40, z=944))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_l", 44, 44, 780), *STEEL), x=-724, y=334, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_r", 44, 44, 780), *STEEL), x=724, y=334, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("fume_hood_canopy", 1520, 532, 180), *ACCENT), y=103, z=1680))
    parts.append(s3d.at(s3d.material(s3d.box("hood_worklight", 1094, 60, 20), *CHEM), y=40, z=1664))
    return s3d.assembly("chem_station_nuka_mixer", *parts)
