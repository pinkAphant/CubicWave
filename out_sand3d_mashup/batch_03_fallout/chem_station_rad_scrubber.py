"""RadAway filtration and radiation-scrubber synthesis bench (1580x760x1920mm)."""
import sand3d as s3d

BENCH = ("painted_metal", "#465854")
ACCENT = ("painted_metal", "#D8A82C")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F2F6")
CHEM = ("light", "#FFCC38")
COPPER = ("copper", "#C0723C")


def build():
    parts = []
    for lx in (-742, 742):
        for ly in (-332, 332):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 56, 56, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1480, 660, 36), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1580, 760, 54), *BENCH), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 1580, 36, 460), *ACCENT), y=362, z=934))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_kettle", 280, 380), *COPPER), x=-550, y=60, z=934))
        parts.append(s3d.at(s3d.material(s3d.dome("boiler_dome", 280, 130), *COPPER), x=-550, y=60, z=1314))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 620), *ACCENT), x=610, y=80, z=256))
        for i, fx in enumerate((-120, 20, 160), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 96, 220), *GLASS), x=fx, y=-40, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 74, 120), *CHEM), x=fx, y=-40, z=944))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_l", 44, 44, 840), *STEEL), x=-754, y=344, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_r", 44, 44, 840), *STEEL), x=754, y=344, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("fume_hood_canopy", 1580, 547, 180), *ACCENT), y=106, z=1740))
    parts.append(s3d.at(s3d.material(s3d.box("hood_worklight", 1137, 60, 20), *CHEM), y=40, z=1724))
    return s3d.assembly("chem_station_rad_scrubber", *parts)
