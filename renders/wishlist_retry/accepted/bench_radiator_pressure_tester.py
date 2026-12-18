"""bench_radiator_pressure_tester — 380x280x110 mm cooling-system pressure tester kit."""
import sand3d as s3d

CASE = ("plastic", "#242628")
CHROME = ("chrome", "#CFD6DC")
GAUGE = ("painted_metal", "#E8E4D8")
RED = ("painted_metal", "#C82824")
BLUE = ("painted_metal", "#2A68B8")
BRASS = ("brass", "#C89B3C")


def build():
    parts = []
    # open case: floor + 4 walls (hollow interior)
    parts.append(s3d.material(s3d.box("case_floor", 380, 280, 12), *CASE))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_front", 380, 12, 68), *CASE), y=-134, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_back", 380, 12, 68), *CASE), y=134, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_left", 12, 256, 68), *CASE), x=-184, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_right", 12, 256, 68), *CASE), x=184, z=12))
    # hinged lid
    lid = s3d.at(s3d.material(s3d.box("tester_lid", 380, 280, 30), *CASE), z=80)
    parts.append(s3d.joint("lid_hinge", lid, on=s3d.bbox(parts[2], "+Y+Z"),
                           kind="revolute", axis="X", range=(0, 100)))
    # chrome hand pump lying in the tray
    with s3d.facets(10):
        pump = s3d.at(s3d.material(s3d.cylinder("hand_pump", 44, 170), *CHROME),
                      x=-150, y=-60, z=34, ry=90)
        parts.append(pump)
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_nozzle", 20, 40), *CHROME),
                            x=20, y=-60, z=34, ry=90))
        # pressure gauge
        parts.append(s3d.at(s3d.material(s3d.cylinder("pressure_gauge", 64, 26), *GAUGE),
                            x=-60, y=60, z=12))
        # color-coded radiator cap adapters
        for i, (mat, x) in enumerate(((RED, 40), (BLUE, 90), (BRASS, 140))):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_adapter_{i}", 30, 24), *mat),
                                x=x, y=60, z=12))
    return s3d.assembly("bench_radiator_pressure_tester", *parts)
