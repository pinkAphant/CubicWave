"""Carved mahogany 17-key kalimba thumb piano with circular soundhole and staggered chrome tines."""
import sand3d as s3d

WALNUT = ("walnut", "#6E3820")
OAK = ("oak", "#C6935A")
CHROME = ("chrome", "#DCE2E8")

W, D, H = 135, 185, 42


def build():
    parts = []
    # Walnut resonant box (135 x 120 x 26 at y=+32) with circular soundhole
    box = s3d.at(s3d.material(s3d.box("kalimba_resonant_box", 135, 120, 26), *WALNUT), y=32, z=0)
    hole = s3d.at(s3d.cylinder("soundhole_tool", 44, 30), y=32, z=-2)
    box = s3d.cut(box, hole)
    parts.append(box)

    # Oak bridge bar seated on top of resonant box
    bridge = s3d.at(s3d.material(s3d.box("kalimba_bridge_bar", 118, 16, 10), *OAK), y=12, z=26)
    parts.append(bridge)

    # 17 staggered chrome steel tines (7 in outer group, 3 in center group)
    with s3d.facets(6):
        for i in range(7):
            tx = -54 + i * 18
            tl = 118 - (i % 2) * 14
            tine = s3d.at(s3d.material(s3d.box(f"kalimba_tine_outer_{i}", 8, tl, 6), *CHROME), x=tx, y=-42 + tl // 2, z=26)
            parts.append(tine)
        for i in range(3):
            tx = -18 + i * 18
            tl = 104 - (i % 2) * 12
            tine = s3d.at(s3d.material(s3d.box(f"kalimba_tine_center_{i}", 8, tl, 6), *CHROME), x=tx, y=-28 + tl // 2, z=26)
            parts.append(tine)
        for i in range(7):
            tx = -54 + i * 18
            tl = 118 - (i % 2) * 14
            tine = s3d.at(s3d.material(s3d.box(f"kalimba_tine_inner_{i}", 8, tl, 6), *CHROME), x=tx, y=-16 + tl // 2, z=26)
            parts.append(tine)

    return s3d.assembly("hobby_kalimba_thumb_piano", *parts)
