"""scrap_fort_airlock_gate — 2400x900x2500 mm wasteland corrugated airlock gatehouse.

Bolted steel channel frame with overhead corrugated brushed-steel lintel, twin
opposing armored painted-metal leaf doors with brass viewport grilles, each leaf
swinging on its own revolute Z hinge (outer_gate_hinge / inner_gate_hinge).
"""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
BRUSHED = ("brushed_steel", "#8E949A")
LEAF = ("painted_metal", "#5B636B")
BRASS = ("brass", "#C9A24B")

W, D, H = 2400, 900, 2500


def build():
    parts = []
    # bolted channel frame: two side columns + overhead lintel
    for sx in (-1, 1):
        col = s3d.at(s3d.material(s3d.box(f"frame_column_{sx}", 200, D, H), *STEEL),
                     x=sx * (W / 2 - 100), z=0)
        parts.append(col)
    lintel = s3d.at(s3d.material(s3d.box("lintel_beam", W - 400, D, 300), *STEEL),
                    z=H - 300)
    parts.append(lintel)
    # corrugated brushed-steel lintel cladding
    for i in range(6):
        rib = s3d.at(s3d.material(s3d.box(f"lintel_rib_{i}", 300, 40, 260), *BRUSHED),
                     x=-1000 + i * 400, y=-D / 2 - 20, z=H - 280)
        parts.append(rib)

    # twin armored leaf doors, each with its own revolute Z hinge
    for sx, name in ((-1, "outer_gate_hinge"), (1, "inner_gate_hinge")):
        leaf = s3d.at(s3d.material(s3d.box(f"door_leaf_{name}", 1000, 60, 2180), *LEAF),
                      x=sx * 500, y=0, z=0)
        grille = s3d.at(s3d.material(s3d.box(f"viewport_grille_{name}", 400, 20, 300), *BRASS),
                        x=sx * 500, y=-40, z=1500)
        bars = []
        for i in range(3):
            bar = s3d.at(s3d.material(s3d.box(f"grille_bar_{name}_{i}", 30, 30, 300), *BRASS),
                         x=sx * 500 - 120 + i * 120, y=-50, z=1500)
            bars.append(bar)
        leaf_grp = s3d.group(f"door_group_{name}", leaf, grille, *bars)
        s3d.joint(name, leaf_grp, on=s3d.bbox(col, "+X-Z"),
                   kind="revolute", axis="Z", range=(0, 95))
        parts.append(leaf_grp)
    return s3d.assembly("scrap_fort_airlock_gate", *parts)
