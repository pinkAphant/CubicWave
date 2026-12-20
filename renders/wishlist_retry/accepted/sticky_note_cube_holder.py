"""Open-front acrylic sticky-note cube with a thick pastel memo stack."""
import sand3d as s3d

ACRYLIC = ("glass", "#E6F4FA")
MEMO = ("fabric", "#F5E668")


def build():
    parts = []
    for name, x in (("dispenser_left", -42), ("dispenser_right", 42)):
        parts.append(s3d.at(s3d.material(s3d.box(name, 8, 92, 86), *ACRYLIC), x=x, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("dispenser_back", 76, 8, 86), *ACRYLIC), y=42, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("dispenser_floor", 76, 84, 8), *ACRYLIC), z=0))
    parts.append(s3d.at(s3d.material(s3d.box("dispenser_top", 76, 84, 8), *ACRYLIC), z=78))
    parts.append(s3d.at(s3d.material(s3d.box("pastel_memo_stack", 72, 72, 62), *MEMO), z=8))
    return s3d.assembly("sticky_note_cube_holder", *parts)
