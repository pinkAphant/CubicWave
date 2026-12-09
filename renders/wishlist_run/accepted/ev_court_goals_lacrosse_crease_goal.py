"""Stylized low-poly lacrosse crease goal with triangular base and deep rear anchor."""
import sand3d as s3d

METAL = ("painted_metal", "#E85820")
NET = ("fabric", "#F4F6F8")
CREASE = ("painted_metal", "#2A9D8F")


def build():
    parts = []
    # Teal crease arc plate at z=0
    crease = s3d.at(s3d.material(s3d.box("crease_arc_plate", 1850, 1850, 16), *CREASE), z=0)
    parts.append(crease)

    # Front upright orange steel pipes (1850 mm wide)
    for side, sx in [("left", -900), ("right", 900)]:
        post = s3d.at(
            s3d.material(s3d.box(f"front_post_{side}", 50, 50, 1850), *METAL),
            x=sx,
            y=-825,
            z=16,
        )
        parts.append(post)

    # Top crossbar at z=1800..1850
    crossbar = s3d.at(
        s3d.material(s3d.box("top_crossbar", 1850, 50, 50), *METAL),
        y=-825,
        z=1800,
    )
    parts.append(crossbar)

    # Rear anchor pipe & side rails tapering to deep rear net anchor
    rear_bar = s3d.at(
        s3d.material(s3d.box("rear_anchor_bar", 1850, 50, 50), *METAL),
        y=825,
        z=16,
    )
    parts.append(rear_bar)

    for side, sx in [("left", -900), ("right", 900)]:
        rail = s3d.at(
            s3d.material(s3d.box(f"side_top_rail_{side}", 50, 1650, 50), *METAL),
            x=sx,
            y=0,
            z=1800,
        )
        parts.append(rail)

    # White netting panels
    back_net = s3d.at(
        s3d.material(s3d.box("back_net_panel", 1740, 16, 1780), *NET),
        y=825,
        z=20,
    )
    parts.append(back_net)

    return s3d.assembly("ev_court_goals_lacrosse_crease_goal", *parts)
