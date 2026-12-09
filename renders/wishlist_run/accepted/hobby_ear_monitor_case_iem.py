"""Open zippered EVA case with custom-molded in-ear monitors and braided cable."""
import sand3d as s3d

FABRIC = ("fabric", "#23262C")
IEM_BLUE = ("glossy_plastic", "#2A68C8")
COPPER = ("copper", "#C87338")
STEEL = ("steel", "#B8C0C8")

WIDTH = 95
DEPTH = 75
HEIGHT = 42


def build():
    parts = []
    # Open zippered EVA case shell (hollowed at z=0)
    case_outer = s3d.at(s3d.material(s3d.box("iem_case_shell", WIDTH, DEPTH, HEIGHT), *FABRIC), z=0)
    case_cav = s3d.at(s3d.box("iem_case_cavity", WIDTH - 12, DEPTH - 12, HEIGHT - 8), z=8)
    parts.append(s3d.cut(case_outer, case_cav))

    # Two custom-molded in-ear monitor shells resting inside
    with s3d.facets(8):
        for side, ix in [("left", -18), ("right", 18)]:
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"iem_shell_{side}", 22, 16), *IEM_BLUE), x=ix, y=6, z=8))
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"iem_nozzle_{side}", 10, 10), *STEEL), x=ix, y=-6, z=12, rx=90))

    # Coiled copper cable
    with s3d.facets(8):
        parts.append(s3d.at(s3d.material(s3d.torus("iem_copper_coil", 34, 6), *COPPER), x=0, y=-14, z=12))

    return s3d.assembly("hobby_ear_monitor_case_iem", *parts)
