"""Folding 8ft party beer-pong table with cup triangles."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
DECK = ("painted_metal", "#1E2226")
NEON = ("painted_metal", "#22D3EE")
RED = ("plastic", "#DC2626")

W, D, H = 2400, 610, 710


def build():
    parts = []
    # Folding aluminium legs seated at z=0
    for sx in (-1080, 1080):
        for sy in (-240, 240):
            parts.append(s3d.at(s3d.material(s3d.box(f"leg_{sx}_{sy}", 44, 44, 650), *ALU), x=sx, y=sy, z=0))
    # Glossy deck with neon lane stripes
    parts.append(s3d.at(s3d.material(s3d.box("pong_deck", W, D, 60), *DECK), z=650))
    for sy in (-220, 220):
        parts.append(s3d.at(s3d.material(s3d.box(f"lane_{sy}", W - 80, 24, 10), *NEON), y=sy, z=700))
    # 20 red Solo cups in 10-pin triangles (4 per side)
    with s3d.facets(8):
        for sx in (-820, 820):
            for row, cnt in enumerate((1, 2, 3, 4)):
                for c in range(cnt):
                    cx = sx + (c - (cnt - 1) / 2) * 96
                    cy = -140 + row * 92
                    parts.append(s3d.at(s3d.material(s3d.cylinder(f"cup_{sx}_{row}_{c}", 72, 96), *RED), x=cx, y=cy, z=710))
    return s3d.assembly("party_beer_pong_table_fold", *parts)
