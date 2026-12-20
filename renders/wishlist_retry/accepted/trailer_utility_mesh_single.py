"""Single-axle mesh-side utility trailer with fold-down rear ramp (1580x3040x1080 mm)."""
import sand3d as s3d

STEEL = ("steel", "#2E3238")
PINE = ("pine", "#9A764C")
RUBBER = ("rubber", "#1E2024")
ALU = ("aluminium", "#B8BFC6")


def build():
    parts = []
    # Angle-iron perimeter frame at z=160..220
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_side_{sx}", 60, 3040, 60), *STEEL), x=sx * 760, z=160))
    for sy in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"frame_end_{sy}", 1460, 60, 60), *STEEL), y=sy * 1490, z=160))
    # Pine plank floor (top at 220)
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"floor_plank_{i}", 1460, 235, 24), *PINE), y=-1230 + i * 246, z=196))
    # Single-axle rubber tires (d=520, centers z=260)
    with s3d.facets(10):
        for sx in (-1, 1):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"tire_{sx}", 520, 180), *RUBBER), x=sx * 700, z=260, ry=90))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"hub_{sx}", 220, 196), *ALU), x=sx * 692, z=260, ry=90))
    # Expanded-metal side rails (z=220..640)
    for sx in (-1, 1):
        parts.append(s3d.at(s3d.material(s3d.box(f"side_rail_{sx}", 36, 2960, 420), *STEEL), x=sx * 772, z=220))
        parts.append(s3d.at(s3d.material(s3d.box(f"top_rail_{sx}", 44, 2960, 40), *STEEL), x=sx * 768, z=640))
    # Front headboard
    parts.append(s3d.at(s3d.material(s3d.box("front_headboard", 1500, 36, 420), *STEEL), y=1472, z=220))
    # Fold-down rear ramp gate on gate_hinge
    gate_panel = s3d.at(s3d.material(s3d.box("rear_gate_panel", 1480, 36, 420), *STEEL), y=-1472, z=220)
    gate_lip = s3d.at(s3d.material(s3d.box("rear_gate_lip", 1480, 44, 40), *STEEL), y=-1472, z=640)
    gate_grp = s3d.group("rear_ramp_gate", gate_panel, gate_lip)
    s3d.joint("gate_hinge", gate_grp, on=s3d.bbox(parts[3], "-Y-Z"), kind="revolute", axis="X", range=(0, 95))
    parts.append(gate_grp)
    return s3d.assembly("trailer_utility_mesh_single", *parts)
