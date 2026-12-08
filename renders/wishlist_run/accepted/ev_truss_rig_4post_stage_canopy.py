"""Stylized 4-post stage canopy truss rig with peaked fabric roof."""
import sand3d as s3d

ALU = ("aluminium", "#C8D0D8")
FABRIC = ("fabric", "#20242A")
STEEL = ("steel", "#2A2E34")


def build():
    parts = []
    # 4 corner box-truss columns (3000 x 3000 x 3000)
    with s3d.facets(8):
        for name, cx, cy in [
            ("fl", -1420, -1420),
            ("fr", 1420, -1420),
            ("bl", -1420, 1420),
            ("br", 1420, 1420),
        ]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"truss_col_{name}", 120, 2840), *ALU), x=cx, y=cy, z=0))
            parts.append(s3d.at(s3d.material(s3d.box(f"truss_base_{name}", 160, 160, 24), *STEEL), x=cx, y=cy, z=0))

    # Top perimeter beams
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_f", 2960, 120, 120), *ALU), y=-1420, z=2840))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_b", 2960, 120, 120), *ALU), y=1420, z=2840))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_l", 120, 2960, 120), *ALU), x=-1420, z=2840))
    parts.append(s3d.at(s3d.material(s3d.box("top_beam_r", 120, 2960, 120), *ALU), x=1420, z=2840))

    # Diagonal corner braces
    for name, cx, cy, rx, ry in [
        ("fl", -1420, -1420, 45, 0),
        ("fr", 1420, -1420, 45, 0),
        ("bl", -1420, 1420, 45, 0),
        ("br", 1420, 1420, 45, 0),
    ]:
        parts.append(s3d.at(s3d.material(s3d.box(f"brace_{name}", 60, 60, 420), *ALU), x=cx, y=cy, z=2480, rx=rx, ry=ry))

    # Peaked fabric roof skin (z = 2920..3000)
    parts.append(s3d.at(s3d.material(s3d.wedge("canopy_roof", 3000, 3000, 80, top=200), *FABRIC), z=2920))

    return s3d.assembly("ev_truss_rig_4post_stage_canopy", *parts)
