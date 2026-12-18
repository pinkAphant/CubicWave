"""scrap_fort_airlock_gate — 2400x900x2500 mm wasteland corrugated airlock gatehouse."""
import sand3d as s3d

STEEL = ("steel", "#4A4E54")
BRUSH = ("brushed_steel", "#8E949A")
LEAF = ("painted_metal", "#5B636B")
BRASS = ("brass", "#C9A24B")


def _door_leaf(tag, sign):
    panel = s3d.material(s3d.box(f"{tag}_panel", 560, 60, 2080), *LEAF)
    grille = s3d.material(s3d.at(s3d.box(f"{tag}_grille", 240, 76, 260), z=1360), *BRASS)
    ribs = [s3d.material(s3d.at(s3d.box(f"{tag}_rib_{i}", 520, 24, 40), y=-38, z=200 + i * 420), *BRUSH) for i in range(4)]
    return s3d.group(f"{tag}_group", panel, grille, *ribs)


def build():
    parts = []
    for sx in (-1, 1):
        parts.append(s3d.material(s3d.at(s3d.box(f"jamb_{sx}", 160, 900, 2500), x=sx * 1120), *STEEL))
    lintel = s3d.material(s3d.at(s3d.box("lintel_beam", 2080, 900, 220), z=2280), *STEEL)
    parts.append(lintel)
    for i in range(4):
        parts.append(s3d.material(s3d.at(s3d.box(f"lintel_rib_{i}", 2080, 30, 50), y=-465, z=2320 + i * 50), *BRUSH))

    left = s3d.at(_door_leaf("outer_leaf", -1), x=-280, z=0)
    s3d.joint("outer_gate_hinge", left, on=s3d.bbox(parts[0], "-X-Z"), kind="revolute", axis="Z", range=(0, 95))
    right = s3d.at(_door_leaf("inner_leaf", 1), x=280, z=0)
    s3d.joint("inner_gate_hinge", right, on=s3d.bbox(parts[1], "+X-Z"), kind="revolute", axis="Z", range=(0, 95))

    return s3d.assembly("scrap_fort_airlock_gate", *parts, left, right)
