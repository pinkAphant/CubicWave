"""DDR-style rhythm dance arcade platform & cabinet seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#383C42")
PINK = ("light", "#FF4E8A")
CYAN = ("light", "#38E8FF")
CHROME = ("chrome", "#CFD6DC")
BLUE = ("painted_metal", "#22387A")
SCREEN = ("light", "#7CFFB8")


def build():
    parts = []
    # Raised dual-pad dance deck (1650 x 1450 x 180)
    parts.append(s3d.at(s3d.material(s3d.box("dance_deck", 1650, 1450, 160), *STEEL), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("center_spine", 220, 1450, 20), *CHROME), z=160))
    with s3d.facets(8):
        for sx in (-520, 520):
            for sy in (-420, 0, 420):
                parts.append(s3d.at(s3d.material(s3d.cylinder(f"arrow_pad_{sx}_{sy}", 240, 20), *PINK), x=sx, y=sy, z=160))

    # Rear chrome safety bars (top at z=2120)
    for sx in (-760, 760):
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_post_f_{sx}", 44, 44, 920), *CHROME), x=sx, y=-660, z=160))
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_post_b_{sx}", 44, 44, 920), *CHROME), x=sx, y=660, z=160))
        parts.append(s3d.at(s3d.material(s3d.box(f"bar_rail_{sx}", 44, 1364, 44), *CHROME), x=sx, z=1036))

    # Tall speaker-and-CRT tower at rear (+Y)
    parts.append(s3d.at(s3d.material(s3d.box("speaker_tower", 1420, 260, 1940), *BLUE), y=580, z=180))
    parts.append(s3d.at(s3d.material(s3d.box("crt_bezel", 620, 40, 480), *STEEL), y=440, z=1180))
    parts.append(s3d.at(s3d.material(s3d.box("crt_screen", 520, 20, 380), *SCREEN), y=420, z=1230))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille_l", 220, 30, 1200), *CHROME), x=-520, y=440, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("speaker_grille_r", 220, 30, 1200), *CHROME), x=520, y=440, z=320))
    parts.append(s3d.at(s3d.material(s3d.box("tower_crown", 1460, 280, 120), *CYAN), y=580, z=2000))

    return s3d.assembly("arcade_rhythm_dance_stage", *parts)
