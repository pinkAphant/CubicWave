"""Autumn gourd and 3-pillar candle dining centerpiece."""
import sand3d as s3d

OAK = ("oak", "#7A4E2D")
ORANGE = ("ceramic", "#EA580C")
AMBER = ("ceramic", "#F59E0B")
CREAM = ("ceramic", "#FAF7F2")
LEAF = ("plastic", "#B45309")
WICK = ("plastic", "#222222")


def build():
    parts = []
    with s3d.facets(8):
        # Bark trencher bowl (520 x 190 x 48 at z=0)
        trencher = s3d.at(
            s3d.material(s3d.box("oak_trencher_bowl", 520, 190, 48), *OAK),
            z=0,
        )
        parts.append(trencher)

        # 3 pillar candles (h=172 at z=48 -> top z=220)
        for cx, mat, ch in [
            (-140, ORANGE, 150),
            (0, AMBER, 172),
            (140, CREAM, 158),
        ]:
            candle = s3d.at(
                s3d.material(s3d.cylinder(f"pillar_candle_{cx}", 64, ch), *mat),
                x=cx,
                y=0,
                z=48,
            )
            parts.append(candle)

        # Mini gourds and leaves around base
        for i, (gx, gy, gd) in enumerate([
            (-210, -45, 56),
            (-180, 45, 48),
            (210, -45, 56),
            (180, 45, 48),
            (-60, -65, 42),
            (60, 65, 42),
        ]):
            gourd = s3d.at(
                s3d.material(s3d.sphere(f"mini_gourd_{i}", gd), *ORANGE),
                x=gx,
                y=gy,
                z=48,
            )
            parts.append(gourd)

        for i, (lx, ly) in enumerate([
            (-100, -60),
            (100, -60),
            (-100, 60),
            (100, 60),
        ]):
            leaf = s3d.at(
                s3d.material(s3d.box(f"autumn_leaf_{i}", 48, 28, 12), *LEAF),
                x=lx,
                y=ly,
                z=48,
            )
            parts.append(leaf)

    return s3d.assembly("thx_harvest_centerpiece_3candle", *parts)
