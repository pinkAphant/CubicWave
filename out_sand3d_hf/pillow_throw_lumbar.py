"""pillow_throw_lumbar — 520x160x300 mm lumbar throw pillow, plump body with woven stripe band and corner tassels."""
import sand3d as s3d

FABRIC = ("fabric", "#4A6862")
STRIPE = ("fabric", "#DFD4BF")
TASSEL = ("fabric", "#DFD4BF")


def _section(h, d, x):
    prof = s3d.rect(h, d, r=min(h // 2 - 5, 24))
    return s3d.at(prof, x=x, ry=90)


def build():
    with s3d.facets(4):
        body = s3d.loft(
            "lumbar_body",
            _section(56, 220, -246),
            _section(146, 286, -112),
            _section(146, 286, 112),
            _section(56, 220, 246),
        )
        stripe = s3d.loft(
            "woven_stripe_band",
            _section(160, 300, -54),
            _section(160, 300, 54),
        )
    body = s3d.material(body, *FABRIC)
    stripe = s3d.material(stripe, *STRIPE)
    tassels = []
    idx = 0
    for sx in (-1, 1):
        for sy in (-1, 1):
            t = s3d.at(
                s3d.material(s3d.box(f"corner_tassel_{idx}", 36, 24, 24), *TASSEL),
                x=sx * 242, y=sy * 98, z=-12,
            )
            tassels.append(t)
            idx += 1
    return s3d.assembly("pillow_throw_lumbar", stripe, body, *tassels)
