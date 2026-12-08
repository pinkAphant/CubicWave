"""Stylized low-poly 10-yard chain-gang down marker scoreboard (1450x380x2250mm)."""
import sand3d as s3d

ORANGE = ("painted_metal", "#E86820")
STEEL = ("steel", "#C4CCD4")
DARK = ("painted_metal", "#1E2228")
WHITE = ("painted_metal", "#F0F4F8")


def build():
    parts = []
    # Pair of striped 10-yard chain-gang poles at z=0
    with s3d.facets(8):
        for side, px in [("left", -650), ("right", 650)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_base_{side}", 120, 80), *DARK), x=px, y=0, z=0))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_shaft_{side}", 56, 2170), *ORANGE), x=px, y=0, z=80))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"pole_cap_{side}", 76, 60), *WHITE), x=px, y=0, z=2190))

    # Crossbar beam connecting poles at z=1850
    parts.append(s3d.at(s3d.material(s3d.box("crossbar_beam", 1300, 60, 60), *DARK), x=0, y=0, z=1850))

    # Hanging steel chain links (low-poly boxes)
    for i in range(6):
        parts.append(s3d.at(s3d.material(s3d.box(f"chain_link_{i}", 36, 36, 60), *STEEL), x=-120 + i * 48, y=0, z=1790))

    # Flip-number down box centered at z=1420
    parts.append(s3d.at(s3d.material(s3d.box("down_box_frame", 420, 140, 360), *DARK), x=0, y=0, z=1240))
    parts.append(s3d.at(s3d.material(s3d.box("down_flip_tile", 340, 150, 280), *WHITE), x=0, y=0, z=1270))

    return s3d.assembly("ev_scoreboard_down_marker_chains", *parts)
