"""Candlelit Scribe Lectern with twin brass sconces and glowing flames."""
import sand3d as s3d

PINE = ("pine", "#9C7044")
BRASS = ("brass", "#D8A84E")
FLAME = ("light", "#FFAA33")

WIDTH = 720
DEPTH = 580
HEIGHT = 1360


def build():
    parts = []
    # Base plinth seated at z=0
    plinth = s3d.at(s3d.material(s3d.box("lectern_plinth", 520, 460, 60), *PINE), z=0)
    parts.append(plinth)

    # Central pedestal column
    pedestal = s3d.at(s3d.material(s3d.box("lectern_pedestal", 220, 220, 1020), *PINE), z=60)
    parts.append(pedestal)

    # Lower cubby shelves projecting forward
    for i, sz in enumerate((280, 540, 800)):
        shelf = s3d.at(s3d.material(s3d.box(f"cubby_shelf_{i}", 420, 320, 24), *PINE), y=-120, z=sz)
        parts.append(shelf)

    # Angled reading desk at z=1080..1220
    desk = s3d.at(
        s3d.material(s3d.box("reading_desk", 560, 420, 36), *PINE),
        y=-40,
        z=1120,
        rx=-22,
    )
    parts.append(desk)

    # Twin side brass candle sconces + glowing flames reaching z=1360
    with s3d.facets(8):
        for side, sx in (("left", -320), ("right", 320)):
            arm = s3d.at(s3d.material(s3d.box(f"sconce_arm_{side}", 100, 40, 24), *BRASS), x=sx * 0.92, y=-60, z=1140)
            cup = s3d.at(s3d.material(s3d.cylinder(f"candle_cup_{side}", 64, 48), *BRASS), x=sx, y=-60, z=1164)
            flame = s3d.at(s3d.material(s3d.cone(f"candle_flame_{side}", 36, 148, d2=8), *FLAME), x=sx, y=-60, z=1212)
            parts.extend([arm, cup, flame])

    return s3d.assembly("spell_lectern_candlelit_scribe", *parts)
