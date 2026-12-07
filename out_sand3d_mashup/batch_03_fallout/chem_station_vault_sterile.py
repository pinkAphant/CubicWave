"""Vault-Tec sterile enamel fume-hood chemistry station (1620x780x2040mm)."""
import sand3d as s3d

BENCH = ("painted_metal", "#D8DDD8")
ACCENT = ("painted_metal", "#355A84")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F2F6")
CHEM = ("light", "#48E8FF")
COPPER = ("copper", "#C0723C")


def build():
    parts = []
    for lx in (-762, 762):
        for ly in (-342, 342):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 56, 56, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1520, 680, 36), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1620, 780, 54), *BENCH), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 1620, 36, 460), *ACCENT), y=372, z=934))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_kettle", 280, 380), *COPPER), x=-570, y=60, z=934))
        parts.append(s3d.at(s3d.material(s3d.dome("boiler_dome", 280, 130), *COPPER), x=-570, y=60, z=1314))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 620), *ACCENT), x=630, y=80, z=256))
        for i, fx in enumerate((-120, 20, 160), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 96, 220), *GLASS), x=fx, y=-40, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 74, 120), *CHEM), x=fx, y=-40, z=944))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_l", 44, 44, 960), *STEEL), x=-774, y=354, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_r", 44, 44, 960), *STEEL), x=774, y=354, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("fume_hood_canopy", 1620, 561, 180), *ACCENT), y=109, z=1860))
    parts.append(s3d.at(s3d.material(s3d.box("hood_worklight", 1166, 60, 20), *CHEM), y=40, z=1844))
    return s3d.assembly("chem_station_vault_sterile", *parts)
