"""Electronic soft-tip dartboard with 7-segment LED score display."""
import sand3d as s3d

PLASTIC = ("plastic", "#24282E")
STEEL = ("steel", "#B8C0C8")
LED_RED = ("light", "#FF4238")
LED_GREEN = ("light", "#38E868")


def build():
    parts = []
    with s3d.facets(12):
        # Outer catch ring seated at z=0
        ring = s3d.at(s3d.tube("outer_catch_ring", 560, 520, 48), z=0)
        parts.append(s3d.material(ring, *PLASTIC))

        # Main dartboard face (vertical, front at -Y)
        board = s3d.at(s3d.cylinder("dartboard_face", 500, 36), y=18, z=280, rx=90)
        parts.append(s3d.material(board, *PLASTIC))

        # Bullseye & double ring accents
        bull = s3d.at(s3d.cylinder("bullseye_ring", 96, 12), y=-18, z=280, rx=90)
        parts.append(s3d.material(bull, *LED_GREEN))

        # Lower electronic score display bezel
        bezel = s3d.at(s3d.box("score_bezel", 220, 24, 64), y=-24, z=12)
        parts.append(s3d.material(bezel, *STEEL))

    # 7-segment LED score digits on bezel
    for dx in (-60, 0, 60):
        seg = s3d.at(s3d.box(f"led_digit_{dx}", 36, 12, 40), x=dx, y=-34, z=24)
        parts.append(s3d.material(seg, *LED_RED))

    return s3d.assembly("dartboard_electronic_led", *parts)
