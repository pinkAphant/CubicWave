"""Open 2-burner folding Coleman camp stove with windscreen wings and fuel tank."""
import sand3d as s3d

GREEN = ("painted_metal", "#2E6B42")
RED = ("painted_metal", "#C82824")
CHROME = ("chrome", "#D0D6DC")
BRASS = ("brass", "#D6A84C")
BLACK = ("painted_metal", "#22252A")


def build():
    parts = []
    # Suitcase shell base (540 x 340 x 48 at z=0..48)
    base = s3d.at(s3d.material(s3d.box("stove_base_shell", 540, 340, 48), *GREEN), z=0)
    parts.append(base)

    # Twin burner bowls + chrome grates + brass valves
    with s3d.facets(8):
        for side, bx in [("left", -140), ("right", 140)]:
            bowl = s3d.at(s3d.material(s3d.cylinder(f"burner_bowl_{side}", 150, 26), *BLACK), x=bx, y=20, z=48)
            grate = s3d.at(s3d.material(s3d.torus(f"burner_grate_{side}", 140, 16), *CHROME), x=bx, y=20, z=74)
            valve = s3d.at(s3d.material(s3d.cylinder(f"burner_valve_{side}", 28, 34), *BRASS), x=bx, y=-110, z=48)
            parts.extend([bowl, grate, valve])

    # Side red fuel tank on right (+X)
    with s3d.facets(10):
        tank = s3d.at(s3d.material(s3d.cylinder("fuel_tank", 110, 180), *RED), x=215, y=-115, z=48)
        parts.append(tank)

    # Hinged windscreen lid + left/right wind wings grouped on lid_hinge
    lid_panel = s3d.at(s3d.material(s3d.box("windscreen_lid", 540, 340, 14), *GREEN), z=96)
    wing_l = s3d.at(s3d.material(s3d.box("wind_wing_left", 14, 280, 44), *GREEN), x=-263, z=52)
    wing_r = s3d.at(s3d.material(s3d.box("wind_wing_right", 14, 280, 44), *GREEN), x=263, z=52)
    lid_grp = s3d.group("stove_lid_group", lid_panel, wing_l, wing_r)
    parts.append(s3d.joint("lid_hinge", lid_grp, on=s3d.bbox(base, "+Y+Z"), kind="revolute", axis="X", range=(0, 95)))

    return s3d.assembly("roadtrip_twin_burner_camp_stove", *parts)
