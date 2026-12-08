"""Wooden skull-niche cabinet altar with 12 cubbies, miniature calaveras, and candles."""
import sand3d as s3d

WALNUT = ("walnut", "#4A2B1A")
BONE = ("ceramic", "#F2E9D8")
CANDLE = ("ceramic", "#E8DCC4")
FLAME = ("light", "#FFAA2B")

WIDTH = 880
DEPTH = 420
HEIGHT = 1680


def build():
    parts = []
    # Base plinth (z=0..80)
    plinth = s3d.at(s3d.material(s3d.box("cabinet_plinth", WIDTH, DEPTH, 80), *WALNUT), z=0)
    parts.append(plinth)

    # Outer side walls (z=80..1520)
    for side, sx in [("left", -1), ("right", 1)]:
        wall = s3d.at(
            s3d.material(s3d.box(f"cabinet_side_{side}", 40, DEPTH, 1440), *WALNUT),
            x=sx * (WIDTH // 2 - 20),
            z=80,
        )
        parts.append(wall)

    # Back panel (z=80..1520)
    back = s3d.at(
        s3d.material(s3d.box("cabinet_back", WIDTH - 80, 24, 1440), *WALNUT),
        y=DEPTH // 2 - 12,
        z=80,
    )
    parts.append(back)

    # 4 horizontal shelf slabs (z=80, 420, 760, 1100, 1440)
    for i, sz in enumerate([80, 420, 760, 1100, 1440]):
        shelf = s3d.at(
            s3d.material(s3d.box(f"cabinet_shelf_{i}", WIDTH - 80, DEPTH - 24, 24), *WALNUT),
            y=-12,
            z=sz,
        )
        parts.append(shelf)

    # 3 vertical dividers (x=+-140)
    for side, dx in [("left", -140), ("right", 140)]:
        div = s3d.at(
            s3d.material(s3d.box(f"cabinet_divider_{side}", 24, DEPTH - 24, 1336), *WALNUT),
            x=dx,
            y=-12,
            z=104,
        )
        parts.append(div)

    # Scalloped cornice (z=1520..1680)
    cornice = s3d.at(
        s3d.material(s3d.box("scalloped_cornice", WIDTH, DEPTH, 120), *WALNUT),
        z=1520,
    )
    parts.append(cornice)

    # 12 miniature calaveras (3 cols x 4 rows)
    for row, cz in enumerate([104, 444, 784, 1124]):
        for col, cx in enumerate([-280, 0, 280]):
            skull = s3d.at(
                s3d.material(s3d.box(f"calavera_{row}_{col}", 64, 64, 72), *BONE),
                x=cx,
                y=-40,
                z=cz,
            )
            parts.append(skull)

    # 4 small candles on top of cornice (z=1640..1680)
    for idx, cx in enumerate([-300, -100, 100, 300]):
        with s3d.facets(6):
            candle = s3d.at(
                s3d.material(s3d.cylinder(f"top_candle_{idx}", 36, 40), *CANDLE),
                x=cx,
                y=0,
                z=1640,
            )
            flame = s3d.at(
                s3d.material(s3d.cone(f"top_flame_{idx}", 16, 16, d2=4), *FLAME),
                x=cx,
                y=0,
                z=1664,
            )
            parts.extend([candle, flame])

    return s3d.assembly("wf_ddlm_ofrenda_skull_cabinet", *parts)
