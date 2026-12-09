"""Elevated scrap-metal watch nest with angled pipe legs, parapet, and ladder."""
import sand3d as s3d

STEEL = ("steel", "#5C4030")
PINE = ("pine", "#8B6C4A")
PARAPET = ("brushed_steel", "#888E94")

W, D, H = 1800, 1800, 2600
DECK_Z = 1600


def build():
    parts = []
    # Four angled steel pipe legs (z=0..1600)
    with s3d.facets(12):
        for i, (lx, ly) in enumerate(((-720, -720), (720, -720), (-720, 720), (720, 720))):
            leg = s3d.material(s3d.cylinder(f"pipe_leg_{i}", 72, 1620), *STEEL)
            parts.append(s3d.at(leg, x=lx, y=ly, z=0))

    # Diagonal angle-iron struts connecting legs to deck
    for i, (lx, ly) in enumerate(((-720, -720), (720, -720), (-720, 720), (720, 720))):
        strut = s3d.material(s3d.box(f"angle_strut_{i}", 48, 48, 620), *STEEL)
        parts.append(s3d.at(strut, x=lx * 0.82, y=ly * 0.82, z=780, ry=28 if lx < 0 else -28))

    # Pine plank deck at z=1600..1660
    deck = s3d.material(s3d.box("watch_deck", W, D, 60), *PINE)
    parts.append(s3d.at(deck, z=DECK_Z))

    # Chest-high corrugated brushed_steel parapet panels (z=1660..2600)
    for i, py in enumerate((-870, 870)):
        panel = s3d.material(s3d.box(f"parapet_y_{i}", W, 40, 940), *PARAPET)
        parts.append(s3d.at(panel, y=py, z=1660))
    for i, px in enumerate((-870, 870)):
        panel = s3d.material(s3d.box(f"parapet_x_{i}", 40, D - 80, 940), *PARAPET)
        parts.append(s3d.at(panel, x=px, z=1660))

    # Front timber access ladder on -Y (y=-900..-1020)
    for i, lx in enumerate((-240, 240)):
        rail = s3d.material(s3d.box(f"ladder_rail_{i}", 44, 44, 1660), *PINE)
        parts.append(s3d.at(rail, x=lx, y=-940, z=0))
    for r in range(5):
        rung = s3d.material(s3d.box(f"ladder_rung_{r}", 480, 32, 32), *PINE)
        parts.append(s3d.at(rung, y=-940, z=240 + r * 280))

    return s3d.assembly("scrap_fort_watch_nest", *parts)
