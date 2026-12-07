"""Slatted pine record milk crate packed tightly with 12 colorful 12-inch vinyl LP sleeves."""
import sand3d as s3d

PINE = ("pine", "#CE9F66")
LP_COLORS = [
    "#DE5842", "#3B82C4", "#E5B83B", "#2E8C5E",
    "#8E58B5", "#E88438", "#F2EFE6", "#D64E8A",
    "#2A5D8C", "#52A868", "#C9342C", "#4A5260",
]


def build():
    parts = []
    # Crate floor slab (raised to z=4 so it never shares z=0 plane with corner posts)
    floor = s3d.at(
        s3d.material(s3d.box("crate_floor", 336, 336, 20), *PINE),
        z=4,
    )
    parts.append(floor)

    # 4 corner posts (310 mm tall, inset 4 mm from outer slats)
    for sx in (-1, 1):
        for sy in (-1, 1):
            post = s3d.at(
                s3d.material(s3d.box(f"corner_post_{sx}_{sy}", 28, 28, 310), *PINE),
                x=sx * 162,
                y=sy * 162,
                z=0,
            )
            parts.append(post)

    # Front/back and left/right slats (3 levels)
    for z_slat in (24, 130, 256):
        slat_f = s3d.at(
            s3d.material(s3d.box(f"slat_front_{z_slat}", 360, 14, 44), *PINE),
            y=-173,
            z=z_slat,
        )
        slat_b = s3d.at(
            s3d.material(s3d.box(f"slat_back_{z_slat}", 360, 14, 44), *PINE),
            y=173,
            z=z_slat,
        )
        slat_l = s3d.at(
            s3d.material(s3d.box(f"slat_left_{z_slat}", 14, 332, 44), *PINE),
            x=-173,
            z=z_slat,
        )
        slat_r = s3d.at(
            s3d.material(s3d.box(f"slat_right_{z_slat}", 14, 332, 44), *PINE),
            x=173,
            z=z_slat,
        )
        parts.extend([slat_f, slat_b, slat_l, slat_r])

    # 12 upright 12-inch vinyl LP sleeves resting cleanly on crate floor z=24 (top at z=340)
    for i, hex_c in enumerate(LP_COLORS):
        y_pos = -132 + i * 24
        x_stagger = -6 if i % 2 == 0 else 6
        lp = s3d.at(
            s3d.material(s3d.box(f"vinyl_lp_{i}", 316, 18, 316), "plastic", hex_c),
            x=x_stagger,
            y=y_pos,
            z=24,
        )
        parts.append(lp)

    return s3d.assembly("tech_vinyl_crate_filled", *parts)
