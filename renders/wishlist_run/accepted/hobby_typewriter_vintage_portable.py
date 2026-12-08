"""Retro 1950s mint-green manual portable typewriter."""
import sand3d as s3d

MINT = ("painted_metal", "#6AB89C")
DARK = ("painted_metal", "#2A2E34")
RUBBER = ("rubber", "#1E2024")
PAPER = ("fabric", "#F6F4EC")
CHROME = ("chrome", "#D8DEE6")
KEY_CAP = ("plastic", "#F4F2E8")

WIDTH = 340
DEPTH = 320
HEIGHT = 165


def build():
    parts = []
    # Lower typewriter chassis (340 x 240 x 68 at y=+40 -> y=-80..+160)
    chassis = s3d.at(
        s3d.material(s3d.box("typewriter_chassis", WIDTH, 240, 68), *MINT),
        x=0,
        y=40,
        z=0,
    )
    parts.append(chassis)

    # Upper sloped carriage deck (320 x 160 x 52 at y=-80 -> y=-160..0)
    deck = s3d.at(
        s3d.material(s3d.box("typewriter_deck", 320, 160, 52), *MINT),
        x=0,
        y=-80,
        z=68,
    )
    parts.append(deck)

    # Rubber platen roller + chrome return lever + paper sheet
    with s3d.facets(8):
        platen = s3d.at(
            s3d.material(s3d.cylinder("platen_roller", 44, 300), *RUBBER),
            x=-150,
            y=-110,
            z=120,
            ry=90,
        )
        parts.append(platen)

    paper = s3d.at(
        s3d.material(s3d.box("paper_sheet", 210, 10, 110), *PAPER),
        x=0,
        y=-110,
        z=55,
    )
    parts.append(paper)

    lever = s3d.at(
        s3d.material(s3d.box("return_lever", 12, 64, 12), *CHROME),
        x=-164,
        y=-110,
        z=120,
    )
    parts.append(lever)

    # 44 round keys in 4 staggered rows
    with s3d.facets(6):
        for row in range(4):
            ky = -10 + row * 34
            kz = 68 - row * 10
            for col in range(11):
                kx = -120 + col * 24 + (row % 2) * 12
                key = s3d.at(
                    s3d.material(s3d.cylinder(f"key_{row}_{col}", 18, 10), *KEY_CAP),
                    x=kx,
                    y=ky,
                    z=kz,
                )
                parts.append(key)

    return s3d.assembly("hobby_typewriter_vintage_portable", *parts)
