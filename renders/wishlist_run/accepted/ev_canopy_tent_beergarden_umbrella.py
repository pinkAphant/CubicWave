"""Stylized low-poly beergarden umbrella canopy with integrated pine picnic table."""
import sand3d as s3d

PINE = ("pine", "#C4965A")
FABRIC = ("fabric", "#1E5838")
STEEL = ("steel", "#3A3F45")


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal parasol pole and base
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_base", 320, 60), *STEEL), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 64, 2450), *STEEL), z=60))
        # Octagonal parasol canopy (2100 x 2100)
        parts.append(s3d.at(s3d.material(s3d.cone("parasol_canopy", 2100, 380, d2=180), *FABRIC), z=2070))
        parts.append(s3d.at(s3d.material(s3d.cylinder("parasol_crown", 120, 80), *STEEL), z=2370))

    # Integrated pine picnic table top (1400 x 700 x 40 at z=720)
    parts.append(s3d.at(s3d.material(s3d.box("picnic_tabletop", 1400, 700, 40), *PINE), z=720))
    # Table legs
    for sx in (-580, 580):
        parts.append(s3d.at(s3d.material(s3d.box(f"table_leg_{sx}", 60, 60, 720), *PINE), x=sx, z=0))
    # Integrated benches (1400 x 260 x 40 at z=420)
    for sy in (-480, 480):
        parts.append(s3d.at(s3d.material(s3d.box(f"bench_seat_{sy}", 1400, 260, 40), *PINE), y=sy, z=420))
        for sx in (-520, 520):
            parts.append(s3d.at(s3d.material(s3d.box(f"bench_leg_{sy}_{sx}", 50, 50, 420), *PINE), x=sx, y=sy, z=0))

    return s3d.assembly("ev_canopy_tent_beergarden_umbrella", *parts)
