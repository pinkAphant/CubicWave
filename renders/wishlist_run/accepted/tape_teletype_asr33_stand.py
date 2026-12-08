"""Classic ASR-33 teletypewriter printer on pedestal stand seated at z=0."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
BEIGE = ("plastic", "#C6BFB0")
DARK = ("plastic", "#24262A")
PAPER = ("plastic", "#F2EFE6")


def build():
    parts = []
    # Four-leg tubular steel pedestal stand (620 x 560 x 620)
    for sx in (-280, 280):
        for sy in (-250, 250):
            parts.append(s3d.at(s3d.material(s3d.box(f"stand_leg_{sx}_{sy}", 44, 44, 620), *STEEL), x=sx, y=sy, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("stand_top_plate", 620, 560, 24), *STEEL), z=620))

    # Beige teletype main housing (560 x 440 x 220)
    parts.append(s3d.at(s3d.material(s3d.box("teletype_housing", 560, 440, 220), *BEIGE), z=644))
    # Sloped keyboard deck
    parts.append(s3d.at(s3d.material(s3d.box("keyboard_deck", 480, 180, 48), *DARK), y=-170, z=660))
    # Paper roll spindle + paper sheet
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.cylinder("paper_roll", 110, 260), *PAPER), x=-120, y=120, z=850, ry=90))
    parts.append(s3d.at(s3d.material(s3d.box("paper_sheet", 210, 12, 140), *PAPER), x=120, y=160, z=820))
    # Side punch-tape reader
    parts.append(s3d.at(s3d.material(s3d.box("punch_tape_reader", 80, 220, 120), *DARK), x=250, y=-40, z=720))

    return s3d.assembly("tape_teletype_asr33_stand", *parts)
