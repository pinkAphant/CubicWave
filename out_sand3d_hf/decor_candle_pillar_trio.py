"""Cozy cluster of 3 staggered-height pillar candles on a circular walnut tray."""
import sand3d as s3d

WALNUT = ("walnut", "#664125")
WAX = ("plastic", "#F4EDE0")
FLAME = ("light", "#FFCA4B")


def build():
    parts = []

    # 200 mm dia x 18 mm rimmed circular walnut candle tray at z=0
    with s3d.facets(12):
        tray_raw = s3d.at(
            s3d.material(s3d.cylinder("walnut_tray", 200, 18), *WALNUT),
            x=0,
            y=0,
            z=0,
        )
        tray_cut = s3d.at(
            s3d.cylinder("tray_recess_cut", 180, 10),
            x=0,
            y=0,
            z=12,
        )
        tray = s3d.cut(tray_raw, tray_cut)
        parts.append(tray)

    # 3 staggered-height pillar candles (200, 155, 115 mm, d=68 mm) with golden teardrop flames
    candles = [
        ("tall", -34, -22, 200, 10),
        ("mid", 40, -18, 155, 10),
        ("short", 2, 42, 117, 8),
    ]
    with s3d.facets(8):
        for name, cx, cy, ch, cz in candles:
            wax_raw = s3d.at(
                s3d.material(s3d.cylinder(f"candle_{name}", 68, ch), *WAX),
                x=cx,
                y=cy,
                z=cz,
            )
            pool_cut = s3d.at(
                s3d.cylinder(f"pool_cut_{name}", 52, 10),
                x=cx,
                y=cy,
                z=cz + ch - 6,
            )
            candle = s3d.cut(wax_raw, pool_cut)
            flame = s3d.at(
                s3d.material(s3d.cone(f"flame_{name}", 16, 36, d2=4), *FLAME),
                x=cx,
                y=cy,
                z=cz + ch - 6,
            )
            parts.extend([candle, flame])

    return s3d.assembly("decor_candle_pillar_trio", *parts)
