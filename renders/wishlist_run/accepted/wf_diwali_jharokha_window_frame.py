"""Carved Rajasthani jharokha balcony window frame with stepped diya ledge."""
import sand3d as s3d

MARBLE = ("marble", "#D8CBB8")
TEAK = ("walnut", "#5A3822")
BRASS = ("brass", "#D6A84C")
DIYA_LIGHT = ("light", "#FFAA38")


def build():
    parts = []
    # Stepped marble base plinth (960 x 260 x 120)
    plinth_1 = s3d.at(s3d.material(s3d.box("jharokha_plinth_lower", 960, 260, 60), *MARBLE), z=0)
    plinth_2 = s3d.at(s3d.material(s3d.box("jharokha_plinth_upper", 900, 220, 60), *MARBLE), z=60)
    parts.extend([plinth_1, plinth_2])

    # Twin flanking marble columns (z=120..1220)
    for side, cx in [("left", -390), ("right", 390)]:
        col = s3d.at(s3d.material(s3d.box(f"jharokha_column_{side}", 90, 90, 1100), *MARBLE), x=cx, z=120)
        cap = s3d.at(s3d.material(s3d.box(f"jharokha_capital_{side}", 120, 120, 40), *MARBLE), x=cx, z=1220)
        parts.extend([col, cap])

    # Carved teak latticed shutters (open window)
    for side, sx in [("left", -220), ("right", 220)]:
        shutter = s3d.at(s3d.material(s3d.box(f"jharokha_shutter_{side}", 180, 24, 680), *TEAK), x=sx, y=20, z=320)
        parts.append(shutter)

    # Overhanging cusped sandstone/marble arch lintel (z=1260..1450)
    lintel = s3d.at(s3d.material(s3d.box("jharokha_lintel", 960, 180, 80), *MARBLE), z=1260)
    arch_crown = s3d.at(s3d.material(s3d.box("jharokha_arch_crown", 420, 140, 110), *MARBLE), z=1340)
    parts.extend([lintel, arch_crown])

    # Brass diya sconce shelf projecting on front
    diya_shelf = s3d.at(s3d.material(s3d.box("jharokha_diya_shelf", 680, 110, 24), *BRASS), y=-95, z=240)
    parts.append(diya_shelf)
    for dx in (-220, 0, 220):
        diya = s3d.at(s3d.material(s3d.box(f"jharokha_diya_{dx}", 48, 48, 36), *DIYA_LIGHT), x=dx, y=-105, z=264)
        parts.append(diya)

    return s3d.assembly("wf_diwali_jharokha_window_frame", *parts)
