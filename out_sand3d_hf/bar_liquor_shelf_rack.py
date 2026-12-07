"""Back-bar 3-tier illuminated stepped liquor bottle display riser."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2E1B")
AMBER = ("light", "#FFBE5C")
BOTTLE_MATS = [
    ("green", ("glass", "#58A85C")),
    ("amber", ("glass", "#C87B28")),
    ("clear", ("glass", "#D9E8EE")),
    ("ruby", ("glass", "#9A2828")),
    ("cobalt", ("glass", "#3864B0")),
]
CAP_GOLD = ("brass", "#D4A446")

WIDTH = 1500
DEPTH = 420


def build():
    parts = []
    # 3-step dark walnut staircase box (1500 x 420) + glowing amber light diffuser strips
    tiers = [
        (1, -140, 70, 140),
        (2, 0, 135, 140),
        (3, 140, 205, 140),
    ]
    for t_idx, ty, th, td in tiers:
        step = s3d.at(
            s3d.material(s3d.box(f"liquor_tier_step_{t_idx}", WIDTH, td, th - 12), *WALNUT),
            y=ty,
            z=0,
        )
        diffuser = s3d.at(
            s3d.material(s3d.box(f"liquor_tier_light_{t_idx}", WIDTH - 20, td - 16, 12), *AMBER),
            y=ty,
            z=th - 12,
        )
        parts.extend([step, diffuser])

        # 6 varied faceted glass liquor bottles per tier (18 total)
        with s3d.facets(6):
            for b_idx in range(6):
                bx = -600 + b_idx * 240
                bname, bmat = BOTTLE_MATS[(t_idx + b_idx) % len(BOTTLE_MATS)]
                bh = 135 + ((t_idx * 3 + b_idx) % 3) * 24
                body = s3d.at(
                    s3d.material(s3d.cylinder(f"liquor_bottle_{t_idx}_{b_idx}_{bname}", 66, bh), *bmat),
                    x=bx,
                    y=ty,
                    z=th,
                )
                neck = s3d.at(
                    s3d.material(s3d.cylinder(f"liquor_neck_{t_idx}_{b_idx}", 26, 36), *bmat),
                    x=bx,
                    y=ty,
                    z=th + bh,
                )
                cap = s3d.at(
                    s3d.material(s3d.cylinder(f"liquor_cap_{t_idx}_{b_idx}", 28, 16), *CAP_GOLD),
                    x=bx,
                    y=ty,
                    z=th + bh + 36,
                )
                parts.extend([body, neck, cap])

    return s3d.assembly("bar_liquor_shelf_rack", *parts)
