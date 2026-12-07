"""pillow_throw_lumbar — 520x160x300 mm lumbar throw pillow, plump body with woven stripe band and corner tassels."""
import sand3d as s3d

FABRIC = ("fabric", "#4A6862")
STRIPE = ("fabric", "#DFD4BF")
TASSEL = ("fabric", "#DFD4BF")


def _section(h, x):
    prof = s3d.rect(h, 280, r=min(h // 2 - 5, 25))
    return s3d.at(prof, x=x, ry=90)


def build():
    with s3d.facets(8):
        body = s3d.loft(
            "lumbar_body",
            _section(60, -248),
            _section(160, -110),
            _section(160, 110),
            _section(60, 248),
        )
    body = s3d.material(body, *FABRIC)
    body = s3d.at(body, z=80)
    stripe = s3d.at(s3d.material(s3d.box("woven_stripe_band", 130, 300, 130), *STRIPE), z=15)
    tassels = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            t = s3d.at(
                s3d.material(s3d.box("corner_tassel", 32, 32, 32), *TASSEL),
                x=sx * 244, y=sy * 134, z=32,
            )
            tassels.append(t)
    return s3d.assembly("pillow_throw_lumbar", body, stripe, *tassels)
