"""Classic chrome tabletop diner napkin dispenser with front and rear napkin cutouts."""
import sand3d as s3d

BRUSHED = ("brushed_steel", "#CFD6DC")
RUBBER = ("rubber", "#1C1E22")
NAPKIN = ("fabric", "#F6F4EC")

W, D, H = 110, 140, 190


def build():
    parts = []
    # 4 tiny rubber pads at z=0 .. 10
    for idx, (px, py) in enumerate(((-40, -54), (40, -54), (-40, 54), (40, 54))):
        pad = s3d.at(s3d.material(s3d.box(f"rubber_pad_{idx+1}", 16, 16, 10), *RUBBER), x=px, y=py, z=0)
        parts.append(pad)

    # Chamfered brushed_steel rectangular shell (110 x 140 x 180 at z=10..190)
    shell_raw = s3d.extrude("dispenser_shell", s3d.rect(110, 140, chamfer=8), 180)
    shell_raw = s3d.at(s3d.material(shell_raw, *BRUSHED), z=10)

    # Front and rear recessed rectangular cutouts
    cut_front = s3d.at(s3d.box("front_napkin_cutout", 76, 20, 118), x=0, y=-66, z=42)
    cut_back = s3d.at(s3d.box("rear_napkin_cutout", 76, 20, 118), x=0, y=66, z=42)
    shell = s3d.cut(shell_raw, cut_front, cut_back)
    parts.append(shell)

    # Crisp white folded paper napkin block inside, protruding 2 mm through both cutouts
    napkin_stack = s3d.at(s3d.material(s3d.box("folded_napkin_stack", 72, 144, 114), *NAPKIN), x=0, y=0, z=44)
    parts.append(napkin_stack)

    return s3d.assembly("diner_napkin_dispenser", *parts)
