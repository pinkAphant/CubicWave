"""1960s tabletop electric reed chord organ with 34 piano keys and 12 chord buttons."""
import sand3d as s3d

WALNUT = ("walnut", "#6E4427")
FABRIC = ("fabric", "#D4C8B4")
WHITE_KEY = ("plastic", "#F4F4F0")
BLACK_KEY = ("plastic", "#1E2024")
RED_BTN = ("plastic", "#D42626")
CREAM_BTN = ("plastic", "#F4F4F0")

W, D, H = 520, 280, 180


def build():
    parts = []
    # Walnut housing (520 x 220 x 140 at y=+30)
    housing = s3d.at(s3d.material(s3d.box("organ_housing", 520, 220, 140), *WALNUT), y=30, z=0)
    parts.append(housing)

    # Fabric speaker grill on front face (y = -80)
    grill = s3d.at(s3d.material(s3d.box("speaker_grill", 440, 12, 96), *FABRIC), y=-82, z=22)
    parts.append(grill)

    # 34 piano keys (28 mm wide, 100 mm deep, 16 mm tall) on front keyboard shelf (y=-100)
    for i in range(34):
        kx = -468 + i * 28
        is_black = (i % 7 in (2, 6))
        if is_black:
            key = s3d.at(s3d.material(s3d.box(f"black_key_{i}", 16, 56, 14), *BLACK_KEY), x=kx, y=-108, z=14)
        else:
            key = s3d.at(s3d.material(s3d.box(f"white_key_{i}", 24, 80, 16), *WHITE_KEY), x=kx, y=-100, z=12)
        parts.append(key)

    # 12 chord buttons (2 rows x 6) on top rear (z=140..160)
    for r in range(2):
        for c in range(6):
            bx = -175 + c * 70
            by = 60 + r * 50
            mat = RED_BTN if (r == 0 and c % 2 == 0) else CREAM_BTN
            btn = s3d.at(s3d.material(s3d.box(f"chord_btn_{r}_{c}", 24, 24, 20), *mat), x=bx, y=by, z=140)
            parts.append(btn)

    return s3d.assembly("hobby_chord_organ_retro_table", *parts)
