"""Classic vintage red pearl-glossy_plastic piano accordion seated upright at z=0."""
import sand3d as s3d

RUBBER = ("rubber", "#1E2024")
RED = ("glossy_plastic", "#C82E2C")
BELLOWS = ("fabric", "#25282E")
CHROME = ("chrome", "#D4DCE0")
WHITE = ("plastic", "#F2EFE6")
BLACK = ("plastic", "#1B1D20")


def build():
    parts = []
    # 4 rubber feet at z=0
    for sx in (-1, 1):
        for sy in (-1, 1):
            parts.append(
                s3d.at(
                    s3d.material(s3d.box(f"rubber_foot_{sx}_{sy}", 36, 36, 16), *RUBBER),
                    x=sx * 160,
                    y=sy * 80,
                    z=0,
                )
            )

    # Left-hand bass casing (x=-212..-108) + proud leather hand strap (reaches x=-220)
    bass = s3d.at(s3d.material(s3d.box("bass_casing", 104, 210, 404), *RED), x=-160, y=5, z=16)
    strap = s3d.at(s3d.material(s3d.box("bass_hand_strap", 12, 130, 240), *BLACK), x=-214, y=5, z=96)
    parts.extend([bass, strap])
    for iz in range(4):
        stud = s3d.at(
            s3d.material(s3d.box(f"bass_stud_{iz}", 14, 14, 14), *WHITE),
            x=-195,
            y=-103,
            z=100 + iz * 64,
        )
        parts.append(stud)

    # Center zigzag-pleated matte-black bellows block (pleats inset 4 mm top/bot)
    bellows_core = s3d.at(s3d.material(s3d.box("bellows_core", 220, 196, 370), *BELLOWS), x=0, y=5, z=32)
    parts.append(bellows_core)
    for ip in range(5):
        px = -84 + ip * 42
        pleat = s3d.at(s3d.material(s3d.box(f"bellows_pleat_{ip}", 18, 210, 362), *BELLOWS), x=px, y=5, z=36)
        parts.append(pleat)

    # Right-hand treble casing (x=+105..+220) with chrome grille & piano keybed (black keys proud on -Y)
    treble = s3d.at(s3d.material(s3d.box("treble_casing", 115, 210, 404), *RED), x=162, y=5, z=16)
    grille = s3d.at(s3d.material(s3d.box("treble_chrome_grille", 50, 190, 350), *CHROME), x=198, y=5, z=42)
    keybed = s3d.at(s3d.material(s3d.box("piano_keybed", 36, 26, 310), *WHITE), x=126, y=-90, z=62)
    parts.extend([treble, grille, keybed])

    # Black sharp keys proud on -Y face of keybed (reaches y=-110 -> total Y = 220 mm)
    for ik in range(5):
        parts.append(
            s3d.at(
                s3d.material(s3d.box(f"black_key_{ik}", 18, 12, 22), *BLACK),
                x=122,
                y=-104,
                z=90 + ik * 56,
            )
        )

    return s3d.assembly("inst_accordion_piano", *parts)
