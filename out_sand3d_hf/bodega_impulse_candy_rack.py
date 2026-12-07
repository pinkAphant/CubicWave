"""Countertop 3-tier checkout impulse candy and gum rack."""
import sand3d as s3d

STEEL = ("steel", "#2A2D32")
RED = ("glossy_plastic", "#E63946")
CANDY_MATS = [
    ("glossy_plastic", "#E63946"),
    ("glossy_plastic", "#457B9D"),
    ("glossy_plastic", "#2A9D8F"),
    ("glossy_plastic", "#F4A261"),
    ("glossy_plastic", "#8E44AD"),
]

WIDTH = 420
DEPTH = 320
HEIGHT = 380


def build():
    parts = []
    # Base & side A-frame supports (z=0..340)
    base = s3d.at(s3d.material(s3d.box("candy_rack_base", WIDTH, DEPTH, 16), *STEEL), z=0)
    parts.append(base)
    for side, sx in [("left", -200), ("right", 200)]:
        upright = s3d.at(
            s3d.material(s3d.box(f"candy_rack_side_{side}", 20, 260, 324), *STEEL),
            x=sx,
            y=30,
            z=16,
        )
        parts.append(upright)

    # 3 stepped display trays stocked with candy bar & gum pack blocks
    tiers = [
        (1, -90, 56),
        (2, -10, 150),
        (3, 70, 244),
    ]
    for t_idx, ty, tz in tiers:
        tray = s3d.at(
            s3d.material(s3d.box(f"candy_tray_{t_idx}", WIDTH - 20, 110, 14), *STEEL),
            y=ty,
            z=tz,
        )
        lip = s3d.at(
            s3d.material(s3d.box(f"candy_tray_lip_{t_idx}", WIDTH - 20, 12, 24), *STEEL),
            y=ty - 49,
            z=tz + 14,
        )
        parts.extend([tray, lip])

        for c_idx in range(5):
            cx = -160 + c_idx * 80
            mat = CANDY_MATS[(t_idx + c_idx) % len(CANDY_MATS)]
            pack = s3d.at(
                s3d.material(s3d.box(f"candy_pack_{t_idx}_{c_idx}", 58, 76, 36), *mat),
                x=cx,
                y=ty,
                z=tz + 12,
            )
            parts.append(pack)

    # Top red header lip reaching z=380 (seated atop uprights z=340..380)
    header = s3d.at(
        s3d.material(s3d.box("candy_rack_header", WIDTH, 28, 40), *RED),
        y=130,
        z=340,
    )
    parts.append(header)

    return s3d.assembly("bodega_impulse_candy_rack", *parts)
