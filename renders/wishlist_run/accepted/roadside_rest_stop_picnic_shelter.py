"""Highway rest-stop picnic table under pitched canopy."""
import sand3d as s3d

CONCRETE = ("concrete", "#888A84")
OAK = ("oak", "#A67848")
METAL = ("painted_metal", "#5D6648")
STEEL = ("steel", "#34383E")


def build():
    slab = s3d.at(s3d.material(s3d.box("rest_stop_slab", 2400, 2200, 120), *CONCRETE), z=0)
    parts = [slab]

    # Four steel posts (2000 x 1800 footprint)
    for sx in (-1000, 1000):
        for sy in (-900, 900):
            post = s3d.at(s3d.material(s3d.box(f"canopy_post_{sx}_{sy}", 80, 80, 2040), *STEEL), x=sx, y=sy, z=120)
            parts.append(post)

    # Oak picnic table (1800 x 700 x 740)
    tabletop = s3d.at(s3d.material(s3d.box("picnic_tabletop", 1800, 700, 60), *OAK), z=680)
    parts.append(tabletop)
    for sx in (-700, 700):
        leg = s3d.at(s3d.material(s3d.box(f"table_leg_{sx}", 80, 560, 560), *OAK), x=sx, z=120)
        parts.append(leg)
    for sy in (-550, 550):
        bench = s3d.at(s3d.material(s3d.box(f"picnic_bench_{sy}", 1800, 280, 50), *OAK), y=sy, z=420)
        parts.append(bench)
        for sx in (-700, 700):
            leg = s3d.at(s3d.material(s3d.box(f"bench_leg_{sx}_{sy}", 60, 200, 300), *OAK), x=sx, y=sy, z=120)
            parts.append(leg)

    # Pitched painted_metal roof (2400 x 2200 x 320)
    roof = s3d.at(s3d.material(s3d.wedge("canopy_roof", 2400, 2200, 320, top=120), *METAL), z=2160)
    parts.append(roof)

    return s3d.assembly("roadside_rest_stop_picnic_shelter", *parts)
