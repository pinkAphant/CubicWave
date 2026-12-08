"""Classic 50s chrome spring-loaded tabletop napkin dispenser seated at z=0."""
import sand3d as s3d

CHROME = ("chrome", "#C8D0D6")
NAPKIN = ("fabric", "#F4F0E6")


def build():
    parts = []
    # Base tray (140 x 110 x 16)
    base = s3d.at(s3d.material(s3d.box("dispenser_base", 140, 110, 16), *CHROME), z=0)
    parts.append(base)

    # Rear upright chrome backplate (140 x 16 x 144 at y=+47, z=16..160)
    back = s3d.at(s3d.material(s3d.box("dispenser_back", 140, 16, 144), *CHROME), y=47, z=16)
    parts.append(back)

    # Left & right side walls (16 x 94 x 110 at x=+-62, z=16..126)
    for side, sx in [("left", -62), ("right", 62)]:
        wall = s3d.at(s3d.material(s3d.box(f"dispenser_wall_{side}", 16, 94, 110), *CHROME), x=sx, y=-8, z=16)
        parts.append(wall)

    # Folded paper napkins peeking out the top (104 x 74 x 24 at z=126..150)
    napkins = s3d.at(s3d.material(s3d.box("folded_napkins", 104, 74, 24), *NAPKIN), y=-4, z=126)
    parts.append(napkins)

    # Front chrome retaining lip (108 x 12 x 44 at y=-49, z=16..60)
    lip = s3d.at(s3d.material(s3d.box("dispenser_front_lip", 108, 12, 44), *CHROME), y=-49, z=16)
    parts.append(lip)

    return s3d.assembly("caddy_napkin_chrome_box", *parts)
