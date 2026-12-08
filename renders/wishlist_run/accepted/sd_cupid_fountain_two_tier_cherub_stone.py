"""Classical two-tier cherub garden fountain seated at z=0 (1100x1100x1480 mm)."""
import sand3d as s3d

CONCRETE = ("concrete", "#DCD6CA")
WATER = ("water", "#68C2E0")
CERAMIC = ("ceramic", "#EAE4D8")


def build():
    parts = []
    with s3d.facets(8):
        basin = s3d.at(s3d.material(s3d.cylinder("catch_basin", 1100, 260), *CONCRETE), z=0)
        basin_cav = s3d.at(s3d.cylinder("basin_cav", 920, 200), z=90)
        parts.append(s3d.cut(basin, basin_cav))
        basin_water = s3d.at(s3d.material(s3d.cylinder("basin_water", 900, 120), *WATER), z=90)
        parts.append(basin_water)
        ped = s3d.at(s3d.material(s3d.cylinder("fluted_pedestal", 340, 620), *CONCRETE), z=260)
        parts.append(ped)
        bowl = s3d.at(s3d.material(s3d.cone("upper_bowl", 220, 240, d2=620), *CONCRETE), z=880)
        bowl_cav = s3d.at(s3d.cone("bowl_cav", 160, 180, d2=520), z=950)
        parts.append(s3d.cut(bowl, bowl_cav))
        bowl_water = s3d.at(s3d.material(s3d.cone("bowl_water", 200, 140, d2=480), *WATER), z=950)
        parts.append(bowl_water)
    # fluted pedestal ribs
    for i in range(8):
        rib = s3d.at(s3d.material(s3d.box(f"ped_rib_{i}", 40, 40, 600), *CONCRETE),
                     x=0, y=170, z=270, rz=i * 45)
        parts.append(rib)
    with s3d.facets(8):
        cherub_body = s3d.at(s3d.material(s3d.sphere("cherub_body", 200), *CERAMIC), z=1120)
        cherub_head = s3d.at(s3d.material(s3d.sphere("cherub_head", 150), *CERAMIC), z=1300)
        parts.extend([cherub_body, cherub_head])
    spout = s3d.at(s3d.material(s3d.cylinder("cherub_spout", 60, 120), *CERAMIC), x=90, z=1200, ry=60)
    parts.append(spout)
    return s3d.assembly("sd_cupid_fountain_two_tier_cherub_stone", *parts)
