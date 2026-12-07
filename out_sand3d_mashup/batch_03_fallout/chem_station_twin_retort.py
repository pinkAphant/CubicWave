"""Twin-retort brass-coil apothecary distillation bench (1600x760x1880mm)."""
import sand3d as s3d

BENCH = ("painted_metal", "#5B4A38")
ACCENT = ("painted_metal", "#C89B38")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F2F6")
CHEM = ("light", "#6BFF6B")
COPPER = ("copper", "#C0723C")


def build():
    parts = []
    for lx in (-752, 752):
        for ly in (-332, 332):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 56, 56, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1500, 660, 36), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1600, 760, 54), *BENCH), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 1600, 36, 460), *ACCENT), y=362, z=934))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_kettle", 280, 380), *COPPER), x=-560, y=60, z=934))
        parts.append(s3d.at(s3d.material(s3d.dome("boiler_dome", 280, 130), *COPPER), x=-560, y=60, z=1314))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 620), *ACCENT), x=620, y=80, z=256))
        for i, fx in enumerate((-120, 20, 160), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 96, 220), *GLASS), x=fx, y=-40, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 74, 120), *CHEM), x=fx, y=-40, z=944))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_l", 44, 44, 800), *STEEL), x=-764, y=344, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_r", 44, 44, 800), *STEEL), x=764, y=344, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("fume_hood_canopy", 1600, 547, 180), *ACCENT), y=106, z=1700))
    parts.append(s3d.at(s3d.material(s3d.box("hood_worklight", 1152, 60, 20), *CHEM), y=40, z=1684))
    return s3d.assembly("chem_station_twin_retort", *parts)
