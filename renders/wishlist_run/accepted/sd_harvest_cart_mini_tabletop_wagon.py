"""Miniature wooden harvest centerpiece wagon with slatted bed, wheels, and produce."""
import sand3d as s3d

OAK = ("oak", "#6B4426")
PINE = ("pine", "#9E6E40")
GOURD = ("plastic", "#E66A1E")
LEAF = ("leaf", "#C84A24")

WHEEL_D = 110
WHEEL_T = 24
BED_W = 240
BED_L = 420
BED_H = 110
SLAT_T = 16


def build():
    parts = []
    # Four oak disk wheels (8-facet cylinders) at z=0
    with s3d.facets(8):
        for side, wx in [("left", -BED_W // 2 - WHEEL_T), ("right", BED_W // 2)]:
            for end, wy in [("front", -BED_L // 2 + 40), ("rear", BED_L // 2 - 40)]:
                wheel = s3d.at(
                    s3d.material(s3d.cylinder(f"wheel_{side}_{end}", WHEEL_D, WHEEL_T), *OAK),
                    x=wx,
                    y=wy,
                    z=WHEEL_D // 2,
                    ry=90,
                )
                parts.append(wheel)

    # Pine slatted bed at z=110 (bed top at z=220)
    bed_floor = s3d.at(
        s3d.material(s3d.box("wagon_bed_floor", BED_W, BED_L, SLAT_T), *PINE),
        z=110,
    )
    parts.append(bed_floor)

    for side, sx in [("left", -BED_W // 2 + SLAT_T // 2), ("right", BED_W // 2 - SLAT_T // 2)]:
        side_rail = s3d.at(
            s3d.material(s3d.box(f"wagon_side_rail_{side}", SLAT_T, BED_L, BED_H - SLAT_T), *PINE),
            x=sx,
            z=110 + SLAT_T,
        )
        parts.append(side_rail)

    for end, sy in [("front", -BED_L // 2 + SLAT_T // 2), ("rear", BED_L // 2 - SLAT_T // 2)]:
        end_rail = s3d.at(
            s3d.material(s3d.box(f"wagon_end_rail_{end}", BED_W - 2 * SLAT_T, SLAT_T, BED_H - SLAT_T), *PINE),
            y=sy,
            z=110 + SLAT_T,
        )
        parts.append(end_rail)

    # Front pull handle extending to y=-260 (total Y = 520 mm)
    handle_bar = s3d.at(
        s3d.material(s3d.box("wagon_pull_handle", BED_W, 20, 20), *OAK),
        y=-BED_L // 2 - 30,
        z=180,
    )
    parts.append(handle_bar)

    # Miniature orange gourds and red leaves inside the bed
    with s3d.facets(6):
        for i, (gx, gy) in enumerate([(-50, -100), (40, -20), (-30, 80), (50, 120)]):
            gourd = s3d.at(
                s3d.material(s3d.sphere(f"mini_gourd_{i}", 56), *GOURD),
                x=gx,
                y=gy,
                z=126,
            )
            parts.append(gourd)

    for i, (lx, ly) in enumerate([(-60, -40), (50, 60), (0, 140)]):
        leaf = s3d.at(
            s3d.material(s3d.box(f"mini_leaf_{i}", 44, 44, 12), *LEAF),
            x=lx,
            y=ly,
            z=180,
            rz=30 + i * 25,
        )
        parts.append(leaf)

    return s3d.assembly("sd_harvest_cart_mini_tabletop_wagon", *parts)
