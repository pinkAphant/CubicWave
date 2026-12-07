"""Slanted 4-tier supermarket magazine and comic wall rack."""
import sand3d as s3d

CHARCOAL = ("painted_metal", "#2F343A")
CHROME = ("chrome", "#D4DCE2")
WHITE = ("plastic", "#F5F3EE")
MAG_COLORS = [
    ("glossy_plastic", "#E74C3C"),
    ("glossy_plastic", "#3498DB"),
    ("glossy_plastic", "#F1C40F"),
    ("glossy_plastic", "#2ECC71"),
    ("glossy_plastic", "#9B59B6"),
    ("glossy_plastic", "#F5F3EE"),
]

WIDTH = 1200
DEPTH = 460
HEIGHT = 1550


def build():
    parts = []
    # Charcoal stepped cascade chassis (z=0..1430)
    base = s3d.at(s3d.material(s3d.box("mag_rack_base", WIDTH, DEPTH, 180), *CHARCOAL), z=0)
    back = s3d.at(s3d.material(s3d.box("mag_rack_back", WIDTH, 48, 1250), *CHARCOAL), y=206, z=180)
    parts.extend([base, back])
    for side, sx in [("left", -580), ("right", 580)]:
        cheek = s3d.at(
            s3d.material(s3d.box(f"mag_rack_cheek_{side}", 40, DEPTH - 48, 1250), *CHARCOAL),
            x=sx,
            y=-24,
            z=180,
        )
        parts.append(cheek)

    # 4 tiered shelves with chrome retainer rails and upright 14 mm magazine cover slabs
    tiers = [
        (1, -120, 180),
        (2, -40, 480),
        (3, 40, 780),
        (4, 120, 1080),
    ]
    for t_idx, ty, tz in tiers:
        shelf = s3d.at(
            s3d.material(s3d.box(f"mag_shelf_{t_idx}", WIDTH - 80, 160, 20), *CHARCOAL),
            y=ty,
            z=tz,
        )
        rail = s3d.at(
            s3d.material(s3d.box(f"mag_retainer_rail_{t_idx}", WIDTH - 80, 12, 24), *CHROME),
            y=ty - 70,
            z=tz + 20,
        )
        parts.extend([shelf, rail])

        for m_idx in range(6):
            mx = -475 + m_idx * 190
            mat = MAG_COLORS[(t_idx + m_idx) % len(MAG_COLORS)]
            mag = s3d.at(
                s3d.material(s3d.box(f"mag_cover_{t_idx}_{m_idx}", 165, 16, 230), *mat),
                x=mx,
                y=ty,
                z=tz + 18,
                rx=-12,
            )
            parts.append(mag)

    # Slanted white header bar at top (z=1430..1550)
    header = s3d.at(
        s3d.material(s3d.box("mag_rack_header_bar", WIDTH, 80, 120), *WHITE),
        y=170,
        z=1430,
    )
    parts.append(header)

    return s3d.assembly("bodega_magazine_tier_rack", *parts)
