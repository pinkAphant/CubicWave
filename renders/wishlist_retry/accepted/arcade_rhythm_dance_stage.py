"""1650x1450x2120 mm DDR-style rhythm dance arcade platform & cabinet."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
PINK = ("light", "#FF4E8A")
CYAN = ("light", "#38E8FF")
CHROME = ("chrome", "#CFD6DC")
BLUE = ("painted_metal", "#22387A")
DARK = ("painted_metal", "#181B20")


def build():
    parts = []
    # Raised dual-pad dance deck (1650 x 1020 x 140 at y=-215)
    deck = s3d.at(s3d.material(s3d.box("dance_deck", 1650, 1020, 140), *STEEL), y=-215, z=0)
    parts.append(deck)

    # Glowing arrow tiles on dance deck
    for idx, (tx, ty, mat) in enumerate([
        (-320, -215, PINK), (320, -215, PINK),
        (0, -420, CYAN), (0, -10, CYAN),
    ]):
        tile = s3d.at(s3d.material(s3d.box(f"arrow_tile_{idx}", 260, 260, 16), *mat), x=tx, y=ty, z=140)
        parts.append(tile)

    # Rear chrome safety bars (y=+295..+725 -> total Y = 1450 mm)
    with s3d.facets(8):
        for side, sx in [("left", -785), ("right", 785)]:
            post_f = s3d.at(s3d.material(s3d.cylinder(f"rail_post_f_{side}", 40, 620), *CHROME), x=sx, y=295, z=140)
            post_b = s3d.at(s3d.material(s3d.cylinder(f"rail_post_b_{side}", 40, 620), *CHROME), x=sx, y=705, z=140)
            top_rail = s3d.at(s3d.material(s3d.cylinder(f"top_rail_{side}", 40, 410), *CHROME), x=sx, y=705, z=760, rx=90)
            parts.extend([post_f, post_b, top_rail])

    # Tall speaker-and-CRT tower at rear (y=+215..+725 = 510 mm deep, z=140..2120)
    tower = s3d.at(s3d.material(s3d.box("crt_tower", 620, 510, 1980), *BLUE), y=470, z=140)
    speaker_l = s3d.at(s3d.material(s3d.box("speaker_col_l", 140, 460, 1900), *DARK), x=-380, y=470, z=140)
    speaker_r = s3d.at(s3d.material(s3d.box("speaker_col_r", 140, 460, 1900), *DARK), x=380, y=470, z=140)
    parts.extend([tower, speaker_l, speaker_r])

    # CRT screen + glowing marquee
    crt = s3d.at(s3d.material(s3d.box("crt_screen", 500, 36, 420), *CYAN), y=205, z=1280)
    marquee = s3d.at(s3d.material(s3d.box("tower_marquee", 900, 460, 180), *PINK), y=470, z=2020)
    parts.extend([crt, marquee])

    return s3d.assembly("arcade_rhythm_dance_stage", *parts)
