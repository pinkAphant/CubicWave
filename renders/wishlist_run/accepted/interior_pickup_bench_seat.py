"""1970s pleated pickup bench seat with tubular steel under-frame."""
import sand3d as s3d

LEATHER = ("leather", "#8A5A38")
STEEL = ("steel", "#2C3034")

WIDTH = 1480
DEPTH = 680
HEIGHT = 780


def build():
    parts = []
    # Steel tubular under-frame seated at z=0
    for sx in (-620, 620):
        for sy in (-240, 240):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 340), *STEEL),
                    x=sx,
                    y=sy,
                    z=0,
                )
            )
    parts.append(s3d.at(s3d.material(s3d.box("frame_front", 1320, 40, 40), *STEEL), y=-240, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("frame_rear", 1320, 40, 40), *STEEL), y=240, z=300))
    parts.append(s3d.at(s3d.material(s3d.box("frame_cross", 40, 520, 40), *STEEL), x=0, z=300))

    # Wide leather cushion base
    parts.append(s3d.at(s3d.material(s3d.box("cushion_base", WIDTH, DEPTH, 120), *LEATHER), z=340))

    # Pleated cushion ribs
    for i in range(6):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"cushion_pleat_{i}", 200, DEPTH - 40, 36), *LEATHER),
                x=-580 + i * 232,
                z=460,
            )
        )

    # Folding backrest (780 mm tall)
    parts.append(s3d.at(s3d.material(s3d.box("backrest", WIDTH, 140, 280), *LEATHER), y=270, z=500))
    for i in range(6):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"back_pleat_{i}", 200, 36, 240), *LEATHER),
                x=-580 + i * 232,
                y=186,
                z=520,
            )
        )

    return s3d.assembly("interior_pickup_bench_seat", *parts)
