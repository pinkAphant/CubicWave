"""C12 3 m heavy gravity steel-roller warehouse conveyor bay."""
import sand3d as s3d

STEEL = ("steel", "#383E46")
GREEN = ("painted_metal", "#34644E")
ROLLER_STEEL = ("brushed_steel", "#C4CCD2")


def build():
    parts = []
    # 3 bolted dark steel H-leg stands (x=-1320, 0, +1320)
    for i, lx in enumerate((-1320, 0, 1320)):
        parts.append(s3d.at(s3d.material(s3d.box(f"h_leg_f_{i}", 56, 56, 720), *STEEL), x=lx, y=-362, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_leg_b_{i}", 56, 56, 720), *STEEL), x=lx, y=362, z=0))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_cross_{i}", 44, 668, 44), *STEEL), x=lx, z=320))
        parts.append(s3d.at(s3d.material(s3d.box(f"h_top_{i}", 44, 668, 44), *STEEL), x=lx, z=676))

    # Twin industrial green side rail channels (3000 x 44 x 100 mm at z=720..820)
    rail_f = s3d.at(s3d.material(s3d.box("green_rail_f", 3000, 44, 100), *GREEN), y=-368, z=720)
    rail_b = s3d.at(s3d.material(s3d.box("green_rail_b", 3000, 44, 100), *GREEN), y=368, z=720)
    parts.extend([rail_f, rail_b])

    # 18 brushed_steel cylindrical rollers (d=60, l=700 mm, facets(8))
    with s3d.facets(8):
        for i in range(18):
            rx = -1360 + i * 160
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"steel_roller_{i}", 60, 700), *ROLLER_STEEL),
                    x=rx, y=350, z=770, rx=90,
                )
            )

    return s3d.assembly("ind_conveyor_roller_3m", *parts)
