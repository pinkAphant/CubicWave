"""Medical Stimpak-brewing rack with glowing reagent flasks (1480x700x1780mm)."""
import sand3d as s3d

BENCH = ("painted_metal", "#5C6A5E")
ACCENT = ("painted_metal", "#C84232")
STEEL = ("steel", "#2A2E34")
GLASS = ("glass", "#D8F2F6")
CHEM = ("light", "#FF4A5C")
COPPER = ("copper", "#C0723C")


def build():
    parts = []
    for lx in (-692, 692):
        for ly in (-302, 302):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{lx}_{ly}", 56, 56, 880), *STEEL), x=lx, y=ly, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("lower_shelf", 1380, 600, 36), *BENCH), z=220))
    parts.append(s3d.at(s3d.material(s3d.box("worktop", 1480, 700, 54), *BENCH), z=880))
    parts.append(s3d.at(s3d.material(s3d.box("backsplash", 1480, 36, 460), *ACCENT), y=332, z=934))
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("boiler_kettle", 280, 380), *COPPER), x=-500, y=60, z=934))
        parts.append(s3d.at(s3d.material(s3d.dome("boiler_dome", 280, 130), *COPPER), x=-500, y=60, z=1314))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gas_tank", 210, 620), *ACCENT), x=560, y=80, z=256))
        for i, fx in enumerate((-120, 20, 160), 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"flask_{i}", 96, 220), *GLASS), x=fx, y=-40, z=934))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"reagent_{i}", 74, 120), *CHEM), x=fx, y=-40, z=944))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_l", 44, 44, 700), *STEEL), x=-704, y=314, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("hood_post_r", 44, 44, 700), *STEEL), x=704, y=314, z=934))
    parts.append(s3d.at(s3d.material(s3d.box("fume_hood_canopy", 1480, 504, 180), *ACCENT), y=98, z=1600))
    parts.append(s3d.at(s3d.material(s3d.box("hood_worklight", 1065, 60, 20), *CHEM), y=40, z=1584))
    return s3d.assembly("chem_station_stimpak_brew", *parts)
