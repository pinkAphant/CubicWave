"""Open 2-burner folding Coleman camp stove with windscreen wings and hinged lid."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E6B42")
RED = ("painted_metal", "#C82824")
CHROME = ("chrome", "#D4DCE0")
BRASS = ("brass", "#D8A84E")
BLACK = ("painted_metal", "#22252A")

W, D, H = 540, 340, 140


def build():
    parts = []
    # Suitcase shell base (z=0..48)
    base_shell = s3d.at(s3d.material(s3d.box("stove_base_shell", 540, 340, 48), *GREEN), z=0)
    parts.append(base_shell)

    # Twin burner bowls + chrome grates + brass valves
    with s3d.facets(10):
        for side, bx in [("left", -135), ("right", 135)]:
            bowl = s3d.at(s3d.material(s3d.cylinder(f"burner_bowl_{side}", 120, 24), *BLACK), x=bx, y=10, z=48)
            grate = s3d.at(s3d.material(s3d.cylinder(f"burner_grate_{side}", 136, 12), *CHROME), x=bx, y=10, z=72)
            valve = s3d.at(s3d.material(s3d.cylinder(f"brass_valve_{side}", 24, 28), *BRASS), x=bx, y=-115, z=48)
            parts.extend([bowl, grate, valve])

    # Side red fuel tank on right (+X)
    with s3d.facets(10):
        tank = s3d.at(s3d.material(s3d.cylinder("fuel_tank", 110, 220), *RED), x=215, y=-110, z=48)
        parts.append(tank)

    # Windscreen wings on left (-X) and rear (+Y)
    wing_l = s3d.at(s3d.material(s3d.box("windscreen_left", 16, 280, 92), *GREEN), x=-262, y=0, z=48)
    wing_b = s3d.at(s3d.material(s3d.box("windscreen_rear", 508, 16, 92), *GREEN), x=0, y=162, z=48)
    parts.extend([wing_l, wing_b])

    # Hinged top lid (z=104..140)
    lid_panel = s3d.at(s3d.material(s3d.box("stove_lid_panel", 540, 340, 36), *GREEN), z=104)
    lid_grp = s3d.group("lid_hinge_group", lid_panel)
    parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(base_shell, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("roadtrip_twin_burner_camp_stove", *parts)
