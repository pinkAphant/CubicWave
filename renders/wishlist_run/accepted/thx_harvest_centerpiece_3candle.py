"""Autumn gourd and 3-pillar candle dining centerpiece."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
CERAMIC_ORANGE = ("ceramic", "#EA580C")
CERAMIC_AMBER = ("ceramic", "#F59E0B")
CERAMIC_CREAM = ("ceramic", "#FAF7F2")
LEAF = ("plastic", "#B45309")
GOURD = ("plastic", "#D97706")
FLAME = ("light", "#FFD166")


def build():
    parts = []
    with s3d.facets(8):
        # Bark trencher bowl (520 x 190 x 48 at z=0)
        trencher = s3d.at(
            s3d.material(s3d.box("oak_trencher_bowl", 520, 190, 48), *OAK),
            z=0,
        )
        parts.append(trencher)

        # 3 pillar candles seated on trencher top (z=48)
        for i, (cx, mat, ch) in enumerate(
            [
                (-140, CERAMIC_ORANGE, 110),
                (0, CERAMIC_AMBER, 140),
                (140, CERAMIC_CREAM, 96),
            ]
        ):
            candle = s3d.at(
                s3d.material(s3d.cylinder(f"pillar_candle_{i}", 56, ch), *mat),
                x=cx,
                y=0,
                z=48,
            )
            flame = s3d.at(
                s3d.material(s3d.cone(f"candle_flame_{i}", 18, 24, d2=4), *FLAME),
                x=cx,
                y=0,
                z=48 + ch,
            )
            parts.extend([candle, flame])

        # Mini gourds and autumn leaves around base
        for i, (gx, gy, gd) in enumerate([(-210, -40, 56), (210, 40, 56), (-60, 60, 44), (60, -60, 44)]):
            gourd = s3d.at(
                s3d.material(s3d.sphere(f"mini_gourd_{i}", gd), *GOURD),
                x=gx,
                y=gy,
                z=48,
            )
            parts.append(gourd)

        for i, (lx, ly, rz) in enumerate([(-180, 50, 25), (180, -50, -25), (0, 70, 10)]):
            leaf = s3d.at(
                s3d.material(s3d.box(f"autumn_leaf_{i}", 64, 36, 10), *LEAF),
                x=lx,
                y=ly,
                z=48,
                rz=rz,
            )
            parts.append(leaf)

    return s3d.assembly("thx_harvest_centerpiece_3candle", *parts)
