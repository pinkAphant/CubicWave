"""bench_radiator_pressure_tester — 380x280x110 mm cooling-system pressure tester kit.

`plastic` (#242628) case holding a `chrome` (#cfd6dc) hand pump with gauge and
color-coded radiator cap adapters (`s3d.facets(10)`).
"""
import sand3d as s3d

PLASTIC = ("plastic", "#242628")
CHROME = ("chrome", "#cfd6dc")
RED = ("plastic", "#b8322a")
BLUE = ("plastic", "#2a5fa8")
WHITE = ("plastic", "#e8e6e0")

W, D, H = 380, 280, 110


def build():
    parts = []
    # case floor + walls (open top)
    parts.append(s3d.material(s3d.box("case_floor", W, D, 12), *PLASTIC))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_f", W, 12, 68), *PLASTIC), y=-134, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_b", W, 12, 68), *PLASTIC), y=134, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_l", 12, 256, 68), *PLASTIC), x=-184, z=12))
    parts.append(s3d.at(s3d.material(s3d.box("case_wall_r", 12, 256, 68), *PLASTIC), x=184, z=12))
    # hinged lid with handle
    lid = s3d.at(s3d.material(s3d.box("lid", W, D, 14), *PLASTIC), z=80)
    handle = s3d.at(s3d.material(s3d.box("lid_handle", 120, 20, 16), *PLASTIC), z=94)
    lid = s3d.group("lid_hinge_group", lid, handle)
    s3d.joint("lid_hinge", lid, on=s3d.bbox(parts[2], "-Y+Z"), kind="revolute", axis="X", range=(0, 100))
    parts.append(lid)
    # chrome hand pump lying in the case
    with s3d.facets(10):
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_barrel", 56, 170), *CHROME), x=-120, y=20, z=40, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_piston", 20, 90), *CHROME), x=50, y=20, z=40, ry=90))
        parts.append(s3d.at(s3d.material(s3d.cylinder("pump_gauge", 60, 26), *CHROME), x=-120, y=20, z=68))
        parts.append(s3d.at(s3d.material(s3d.cylinder("gauge_dial", 48, 8), *WHITE), x=-120, y=20, z=94))
        # color-coded radiator cap adapters
        for i, mat in enumerate((RED, BLUE, WHITE)):
            parts.append(s3d.at(s3d.material(s3d.cylinder(f"cap_adapter_{i}", 34, 40), *mat), x=120, y=-60 + i * 60, z=12))
    return s3d.assembly("bench_radiator_pressure_tester", *parts)
