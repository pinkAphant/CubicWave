"""Twin-bottle nitrous oxide trunk rack with braided steel Y-lines."""
import sand3d as s3d

BOTTLE_BLUE = ("painted_metal", "#265896")
STEEL = ("steel", "#2C3034")
CHROME = ("chrome", "#D4DCE0")


def build():
    parts = []
    with s3d.facets(12):
        for side, bx in [("left", -120), ("right", 120)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"nos_bottle_{side}", 120, 420), *BOTTLE_BLUE), x=bx, y=0, z=20))
            parts.append(s3d.at(s3d.material(s3d.cone(f"nos_dome_{side}", 120, 60, d2=40), *BOTTLE_BLUE), x=bx, y=0, z=440))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"nos_valve_{side}", 28, 80), *CHROME), x=bx, y=0, z=500))

    # Steel cradle base and crossbars
    parts.append(s3d.at(s3d.material(s3d.box("rack_base", 440, 260, 20), *STEEL), x=0, y=0, z=0))
    parts.append(s3d.at(s3d.material(s3d.box("rack_crossbar", 440, 24, 24), *STEEL), x=0, y=0, z=220))
    parts.append(s3d.at(s3d.material(s3d.box("rack_strut_l", 24, 24, 220), *STEEL), x=-208, y=0, z=20))
    parts.append(s3d.at(s3d.material(s3d.box("rack_strut_r", 24, 24, 220), *STEEL), x=208, y=0, z=20))

    # Braided steel Y-lines connecting valves to center manifold
    parts.append(s3d.at(s3d.material(s3d.box("y_line_l", 120, 16, 16), *STEEL), x=-60, y=0, z=520, ry=25))
    parts.append(s3d.at(s3d.material(s3d.box("y_line_r", 120, 16, 16), *STEEL), x=60, y=0, z=520, ry=-25))
    parts.append(s3d.at(s3d.material(s3d.box("y_manifold", 40, 40, 40), *CHROME), x=0, y=0, z=540))

    return s3d.assembly("cockpit_dual_nos_manifold_rack", *parts)
