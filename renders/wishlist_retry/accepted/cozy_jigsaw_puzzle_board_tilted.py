"""Tilted wooden jigsaw puzzle easel board with sorting drawers and half-built puzzle."""
import sand3d as s3d

OAK = ("oak", "#B58352")
FELT = ("fabric", "#2E5B52")
BRASS = ("brass", "#D8A84E")
PIECE_COLORS = [
    ("fabric", "#D64545"),
    ("fabric", "#4588D6"),
    ("fabric", "#E8C547"),
    ("fabric", "#4CAF50"),
    ("fabric", "#9C6ADE"),
    ("fabric", "#F08A4B"),
]


def build():
    parts = []
    # 4 corner brass feet at z=0..12
    with s3d.facets(8):
        for fx in (-350, 350):
            for fy in (-240, 240):
                parts.append(
                    s3d.at(
                        s3d.material(s3d.cylinder(f"foot_{fx}_{fy}", 24, 12), *BRASS),
                        x=fx,
                        y=fy,
                        z=0,
                    )
                )

    # Oak base frame at z=12..42 (760 x 540)
    parts.append(s3d.at(s3d.material(s3d.box("oak_base_frame", 760, 540, 30), *OAK), z=12))

    # 4 side sorting trays (2 left, 2 right) at z=42..76
    for i, ty in enumerate((-130, 130)):
        parts.append(s3d.at(s3d.material(s3d.box(f"tray_left_{i}", 120, 220, 34), *OAK), x=-315, y=ty, z=42))
        parts.append(s3d.at(s3d.material(s3d.box(f"tray_right_{i}", 120, 220, 34), *OAK), x=315, y=ty, z=42))

    # Central felt-lined puzzle board at z=42..60
    parts.append(s3d.at(s3d.material(s3d.box("felt_puzzle_board", 480, 420, 18), *FELT), x=0, y=0, z=42))

    # Colorful puzzle piece clusters seated on felt board (z=60..85)
    with s3d.facets(8):
        for i, (mat, col) in enumerate(PIECE_COLORS):
            px = -140 + (i % 3) * 140
            py = -80 + (i // 3) * 160
            parts.append(
                s3d.at(
                    s3d.material(s3d.cylinder(f"puzzle_piece_{i}", 64, 25), mat, col),
                    x=px,
                    y=py,
                    z=60,
                )
            )

    return s3d.assembly("cozy_jigsaw_puzzle_board_tilted", *parts)
