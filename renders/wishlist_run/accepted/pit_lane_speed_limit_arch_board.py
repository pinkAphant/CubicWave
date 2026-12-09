"""pit_lane_speed_limit_arch_board — 2800x380x2640 mm pit-lane entry speed-limit gantry arch.

Aluminium truss arch (two 120x120x2400 columns at x=+-1340, top chord z=2400..2520)
carrying a dark painted_metal board with an amber 60 KPH LED speed readout.
"""
import sand3d as s3d

ALU = ("aluminium", "#C4CCD2")
BOARD = ("painted_metal", "#242628")
LED = ("light", "#FFAA28")


def build():
    parts = []
    for sx, tag in ((-1, "l"), (1, "r")):
        parts.append(s3d.material(
            s3d.at(s3d.box(f"arch_column_{tag}", 120, 120, 2400), x=sx * 1340, z=0), *ALU))
    parts.append(s3d.material(
        s3d.at(s3d.box("arch_top_chord", 2800, 120, 120), z=2400), *ALU))
    parts.append(s3d.material(
        s3d.at(s3d.box("arch_lower_chord", 2560, 80, 80), z=2240), *ALU))
    parts.append(s3d.material(
        s3d.at(s3d.box("arch_brace_l", 60, 60, 300), x=-1200, z=2280, ry=45), *ALU))
    parts.append(s3d.material(
        s3d.at(s3d.box("arch_brace_r", 60, 60, 300), x=1200, z=2280, ry=-45), *ALU))

    parts.append(s3d.material(
        s3d.at(s3d.box("speed_board", 1500, 60, 560), y=-90, z=1760), *BOARD))
    with s3d.facets(8):
        for i, dx in enumerate((-420, 0, 420)):
            parts.append(s3d.material(
                s3d.at(s3d.cylinder(f"speed_digit_{i}", 260, 40), x=dx, y=-120, z=2040, rx=90), *LED))
    return s3d.assembly("pit_lane_speed_limit_arch_board", *parts)
