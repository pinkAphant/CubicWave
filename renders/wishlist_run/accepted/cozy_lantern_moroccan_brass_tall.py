"""Pierced Moroccan brass floor lantern with warm glowing pillar candle."""
import sand3d as s3d

BRASS = ("brass", "#D9AC3C")
AMBER = ("glass", "#FFCA3A")
FLAME = ("light", "#FFAA2B")
WAX = ("ceramic", "#F4EAD5")


def build():
    parts = []
    with s3d.facets(8):
        # Hexagonal brass base (210 mm across corners)
        base = s3d.at(
            s3d.material(s3d.cylinder("lantern_base", 210, 24), *BRASS),
            z=0,
        )
        # Six corner brass posts (240 deg apart + two on Y axis)
        import math

        for i in range(6):
            ang = math.radians(i * 60)
            px = int(round(88 * math.cos(ang)))
            py = int(round(88 * math.sin(ang)))
            post = s3d.at(
                s3d.material(s3d.box(f"corner_post_{i}", 16, 16, 320), *BRASS),
                x=px,
                y=py,
                z=24,
            )
            parts.append(post)

        # Amber glass panes between posts
        for i in range(6):
            ang = math.radians(i * 60 + 30)
            px = int(round(76 * math.cos(ang)))
            py = int(round(76 * math.sin(ang)))
            pane = s3d.at(
                s3d.material(s3d.box(f"amber_pane_{i}", 78, 10, 300), *AMBER),
                x=px,
                y=py,
                z=34,
                rz=i * 60 + 30,
            )
            parts.append(pane)

        # Top brass collar & pierced onion dome
        top_collar = s3d.at(
            s3d.material(s3d.cylinder("top_collar", 204, 20), *BRASS),
            z=344,
        )
        dome = s3d.at(
            s3d.material(s3d.cone("onion_dome", 204, 96, d2=24), *BRASS),
            z=364,
        )
        finial = s3d.at(
            s3d.material(s3d.sphere("dome_finial", 24), *BRASS),
            z=456,
        )
        parts.extend([base, top_collar, dome, finial])

        # Glowing pillar candle inside
        candle = s3d.at(
            s3d.material(s3d.cylinder("pillar_candle", 48, 180), *WAX),
            z=24,
        )
        flame = s3d.at(
            s3d.material(s3d.cone("candle_flame", 20, 44, d2=4), *FLAME),
            z=204,
        )
        parts.extend([candle, flame])

    return s3d.assembly("cozy_lantern_moroccan_brass_tall", *parts)
