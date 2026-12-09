"""Octagonal patio picnic table with four curved benches and striped umbrella."""
import math
import sand3d as s3d

OAK = ("oak", "#7D5432")
BLUE = ("fabric", "#2452B8")
WHITE = ("fabric", "#FFFFFF")
STEEL = ("brushed_steel", "#AEB5BC")


def build():
    parts = []
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_pedestal_foot", 620, 60), *OAK), z=0))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_pedestal_column", 220, 680), *OAK), z=60))
        parts.append(s3d.at(s3d.material(s3d.cylinder("octagonal_tabletop", 1500, 50), *OAK), z=740))
        parts.append(s3d.at(s3d.material(s3d.cylinder("umbrella_pole", 50, 1460), *STEEL), z=790))
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_canopy", 1650, 320, d2=120), *BLUE), z=1930))
        parts.append(s3d.at(s3d.material(s3d.cone("umbrella_white_crown", 520, 120, d2=120), *WHITE), z=2130))
        parts.append(s3d.at(s3d.material(s3d.sphere("umbrella_finial", 60), *STEEL), z=2190))

    for i in range(4):
        angle = i * 90
        rad = math.radians(angle)
        bx = round(620 * math.cos(rad))
        by = round(620 * math.sin(rad))
        parts.append(s3d.at(s3d.material(s3d.box(f"curved_bench_seat_{i}", 420, 420, 45), *OAK), x=bx, y=by, z=420, rz=angle))
        parts.append(s3d.at(s3d.material(s3d.box(f"curved_bench_leg_{i}", 80, 80, 420), *OAK), x=bx, y=by, z=0))

    return s3d.assembly("sd_picnic_table_octagonal_umbrella_patio", *parts)
