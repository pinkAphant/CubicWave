"""Curved steel sideline team dugout shelter with glass back and 5 bucket seats."""
import sand3d as s3d

STEEL = ("steel", "#383E45")
GLASS = ("glass", "#9EC4D8")
SEAT = ("plastic", "#265898")

W, D, H = 2950, 1350, 2150


def build():
    parts = []
    # Steel floor deck at z=0..80
    deck = s3d.at(s3d.material(s3d.box("dugout_floor_deck", W, D, 80), *STEEL), z=0)
    parts.append(deck)

    # Rear steel back wall + curved roof canopy
    back_wall = s3d.at(s3d.material(s3d.box("dugout_back_wall", W, 80, 1920), *STEEL), y=635, z=80)
    roof = s3d.at(s3d.material(s3d.box("dugout_roof_canopy", W, D, 150), *STEEL), z=2000)
    parts.extend([back_wall, roof])

    # Front & rear steel support columns
    for cx in (-1400, 0, 1400):
        col_f = s3d.at(s3d.material(s3d.box(f"col_f_{cx}", 80, 80, 1920), *STEEL), x=cx, y=-635, z=80)
        parts.append(col_f)

    # Glass back panels between columns
    for i, gx in enumerate((-700, 700)):
        glass = s3d.at(s3d.material(s3d.box(f"back_glass_{i}", 1280, 24, 1100), *GLASS), x=gx, y=610, z=780)
        parts.append(glass)

    # 5 bucket team seats along the back
    for i in range(5):
        sx = -1080 + i * 540
        seat = s3d.at(s3d.material(s3d.box(f"team_seat_{i}", 420, 420, 80), *SEAT), x=sx, y=280, z=420)
        back = s3d.at(s3d.material(s3d.box(f"team_seat_back_{i}", 420, 70, 520), *SEAT), x=sx, y=520, z=420)
        parts.extend([seat, back])

    return s3d.assembly("ev_bleacher_sideline_team_dugout_shelter", *parts)
