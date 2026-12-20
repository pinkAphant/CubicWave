"""Classical two-tier cherub garden fountain seated at z=0."""
import sand3d as s3d

CONCRETE = ("concrete", "#DCD6CA")
WATER = ("water", "#68C2E0")
CERAMIC = ("ceramic", "#EAE4D8")


def build():
    parts = []
    with s3d.facets(8):
        # Octagonal catch basin (1100 x 1100 x 260)
        basin_outer = s3d.at(s3d.cylinder("catch_basin_outer", 1100, 260), z=0)
        basin_cut = s3d.at(s3d.cylinder("catch_basin_cut", 920, 200), z=80)
        basin = s3d.material(s3d.cut(basin_outer, basin_cut), *CONCRETE)
        parts.append(basin)

        # Fluted pedestal (z=80..920)
        ped_base = s3d.at(s3d.cylinder("pedestal_base", 420, 80), z=80)
        ped_shaft = s3d.at(s3d.cylinder("pedestal_shaft", 260, 760), z=160)
        ped_cap = s3d.at(s3d.cylinder("pedestal_cap", 380, 60), z=920)
        parts.extend([
            s3d.material(ped_base, *CONCRETE),
            s3d.material(ped_shaft, *CONCRETE),
            s3d.material(ped_cap, *CONCRETE),
        ])

        # Upper scalloped bowl (z=980..1220)
        upper_bowl = s3d.at(s3d.cone("upper_bowl", 240, 240, d2=560), z=980)
        upper_water = s3d.at(s3d.cylinder("upper_water", 480, 40), z=1160)
        parts.extend([
            s3d.material(upper_bowl, *CONCRETE),
            s3d.material(upper_water, *WATER),
        ])

        # Central ceramic cherub spout (z=1220..1480)
        with s3d.facets(8):
            cherub_body = s3d.at(s3d.sphere("cherub_body", 180), z=1220)
            cherub_head = s3d.at(s3d.sphere("cherub_head", 120), z=1360)
        parts.extend([
            s3d.material(cherub_body, *CERAMIC),
            s3d.material(cherub_head, *CERAMIC),
        ])

    return s3d.assembly("sd_cupid_fountain_two_tier_cherub_stone", *parts)
