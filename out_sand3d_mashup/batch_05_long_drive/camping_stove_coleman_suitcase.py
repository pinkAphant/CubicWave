"""Classic green two-burner folding suitcase camp stove with open windscreens and red fuel tank (560x440x430 mm)."""
import sand3d as s3d

COLE_GRN = ("painted_metal", "#2E5E42")
TANK_RED = ("painted_metal", "#B32B24")
CHROME = ("chrome", "#C6CDD4")
BRASS = ("brass", "#C49A42")


def build():
    parts = []
    # Lower metal suitcase body
    parts.append(s3d.material(s3d.box("case_base", 550, 340, 115), *COLE_GRN))
    # Open upright back lid + hinged side windscreens
    parts.append(s3d.at(s3d.material(s3d.box("back_lid", 550, 26, 315), *COLE_GRN), y=165, z=115))
    for sx in (-270, 270):
        parts.append(s3d.at(s3d.material(s3d.box(f"wind_{sx}", 18, 280, 270), *COLE_GRN), x=sx, y=20, z=115))
    # Twin burner bowls + chrome wire grate bars
    with s3d.facets(16):
        for bx in (-145, 145):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"burner_{bx}", 115, 22), *CHROME), x=bx, z=115))
        # Front horizontal red pressurized fuel cylinder + brass pump knob
        parts.append(s3d.at(s3d.material(s3d.cylinder("fuel_tank", 88, 360), *TANK_RED), x=-180, y=-215, z=65, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("valve_knob", 32, 34), *BRASS), x=195, y=-215, z=65, ry=90))
    for gy in (-95, -35, 25, 85):
        parts.append(s3d.at(s3d.material(s3d.box(f"grate_{gy}", 510, 10, 10), *CHROME), y=gy, z=138))
    asm = s3d.assembly("camping_stove_coleman_suitcase", *parts)
    z_min = s3d.bbox(asm, "-X-Y-Z").origin.z
    return s3d.at(asm, z=-z_min) if abs(z_min) > 0.01 else asm
