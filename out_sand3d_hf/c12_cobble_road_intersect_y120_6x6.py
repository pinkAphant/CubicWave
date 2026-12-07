"""C12 6000x6000x100 mm exact 120-degree Y-fork cobble intersection with compass inlay."""
import math
import sand3d as s3d

CONCRETE = ("concrete", "#585754")
COBBLE = ("rock", "#706D67")
INLAY = ("rock", "#8C877F")

W, D, H = 6000, 6000, 100


def build():
    parts = []
    # Concrete base bed seated at z=0 .. 70
    base_bed = s3d.at(s3d.material(s3d.box("concrete_base_bed", 6000, 6000, 70), *CONCRETE), x=0, y=0, z=0)
    parts.append(base_bed)

    # Three equal radial cobble arms aligned at 0, 120, 240 deg (stepped Z to avoid coplanar Z-fighting)
    arm_len = 2640
    for idx, deg in enumerate((90, 210, 330)):
        rad = math.radians(deg)
        ax = round(1320 * math.cos(rad))
        ay = round(1320 * math.sin(rad))
        arm = s3d.at(
            s3d.material(s3d.box(f"cobble_road_arm_{idx+1}", 2100, arm_len, 24), *COBBLE),
            x=ax, y=ay, z=66 - idx * 4, rz=deg - 90,
        )
        parts.append(arm)

    # Centered 2000 mm 12-sided circular compass inlay at z=64..100 (proud of radial arms)
    with s3d.facets(12):
        compass = s3d.at(s3d.material(s3d.cylinder("compass_center_inlay", 2000, 36), *INLAY), x=0, y=0, z=64)
        parts.append(compass)

    return s3d.assembly("c12_cobble_road_intersect_y120_6x6", *parts)
