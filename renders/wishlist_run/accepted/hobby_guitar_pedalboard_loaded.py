"""Angled aluminum guitar effects pedalboard loaded with 6 stompboxes."""
import sand3d as s3d

ALU = ("aluminium", "#2A2E34")
CHROME = ("chrome", "#DCE2E8")
RUBBER = ("rubber", "#1E2024")
PEDAL_COLORS = [
    ("green", ("painted_metal", "#24A848")),
    ("red", ("painted_metal", "#D42626")),
    ("blue", ("painted_metal", "#2A68C8")),
    ("yellow", ("painted_metal", "#FFCA3A")),
    ("purple", ("painted_metal", "#8C3BD4")),
    ("white", ("painted_metal", "#F4F4F0")),
]


def build():
    parts = []
    # 4 rubber feet at z=0..12
    with s3d.facets(8):
        for i, (fx, fy) in enumerate(((-240, -120), (240, -120), (-240, 120), (240, 120))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"board_foot_{i}", 24, 12), *RUBBER), x=fx, y=fy, z=0))

    # Slatted aluminum pedalboard deck (z=12..32)
    parts.append(s3d.at(s3d.material(s3d.box("board_deck", 560, 320, 20), *ALU), z=12))

    # 6 stomp pedals (3 columns x 2 rows)
    for idx, (pname, mat) in enumerate(PEDAL_COLORS):
        col = idx % 3
        row = idx // 3
        px = -170 + col * 170
        py = -70 + row * 140
        parts.append(s3d.at(s3d.material(s3d.box(f"pedal_{pname}", 110, 110, 42), *mat), x=px, y=py, z=32))
        parts.append(s3d.at(s3d.material(s3d.cylinder(f"switch_{pname}", 18, 21), *CHROME), x=px, y=py - 28, z=74))

    return s3d.assembly("hobby_guitar_pedalboard_loaded", *parts)
