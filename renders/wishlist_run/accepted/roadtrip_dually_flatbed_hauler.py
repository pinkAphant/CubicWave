"""Wide-hip dually flatbed hauler with diamond-plate bed and headache rack."""
import sand3d as s3d

SLATE = ("painted_metal", "#585E64")
BED = ("steel", "#2E3238")
TIRE = ("rubber", "#1E2024")
AMBER = ("light", "#FFAA28")
CHROME = ("chrome", "#D8DEE6")
GLASS = ("glass", "#263848")

WHEEL_D = 820
WHEEL_W = 320


def _wheel(name, x, y, z=0):
    with s3d.facets(14):
        tire = s3d.at(s3d.material(s3d.cylinder(f"{name}_tire", WHEEL_D, WHEEL_W), *TIRE),
                      x=x - WHEEL_W // 2, y=y, z=z + WHEEL_D // 2, ry=90)
        rim = s3d.at(s3d.material(s3d.cylinder(f"{name}_rim", 460, WHEEL_W + 20), *CHROME),
                      x=x - WHEEL_W // 2 - 10, y=y, z=z + WHEEL_D // 2, ry=90)
    return s3d.group(name, tire, rim)


def build():
    parts = []
    # Four wide-hip wheels (dual rear axle)
    for side, wx in [("left", -1020), ("right", 1020)]:
        parts.append(_wheel(f"wheel_front_{side}", wx, -1520))
        parts.append(_wheel(f"wheel_rear_{side}", wx, 1680))

    # Lower chassis pan
    chassis = s3d.at(s3d.material(s3d.box("chassis_pan", 1880, 5960, 180), *BED), x=0, y=0, z=240)
    parts.append(chassis)

    # Crew cab body
    cab_floor = s3d.at(s3d.material(s3d.box("cab_floor", 2080, 1680, 120), *SLATE), x=0, y=-1480, z=420)
    cab_rear = s3d.at(s3d.material(s3d.box("cab_rear_wall", 2080, 120, 920), *SLATE), x=0, y=-680, z=540)
    cab_roof = s3d.at(s3d.material(s3d.box("cab_roof", 2040, 1620, 120), *SLATE), x=0, y=-1480, z=1460)
    parts.extend([cab_floor, cab_rear, cab_roof])

    for side, wx in [("left", -1000), ("right", 1000)]:
        cab_side = s3d.at(s3d.material(s3d.box(f"cab_side_{side}", 80, 1620, 920), *SLATE), x=wx, y=-1480, z=540)
        parts.append(cab_side)

    # Hood, grille, bumpers
    hood = s3d.at(s3d.material(s3d.box("hood", 1920, 1420, 560), *SLATE), x=0, y=-2260, z=420)
    grille = s3d.at(s3d.material(s3d.box("grille", 1120, 60, 380), *BED), x=0, y=-2970, z=520)
    bumper_f = s3d.at(s3d.material(s3d.box("front_bumper", 2180, 180, 220), *BED), x=0, y=-3020, z=280)
    parts.extend([hood, grille, bumper_f])

    # Diamond-plate flatbed bed
    bed_floor = s3d.at(s3d.material(s3d.box("flatbed_floor", 2180, 2880, 120), *BED), x=0, y=1480, z=420)
    bed_l = s3d.at(s3d.material(s3d.box("flatbed_wall_l", 80, 2880, 560), *BED), x=-1050, y=1480, z=540)
    bed_r = s3d.at(s3d.material(s3d.box("flatbed_wall_r", 80, 2880, 560), *BED), x=1050, y=1480, z=540)
    bed_tail = s3d.at(s3d.material(s3d.box("flatbed_tailgate", 2180, 80, 560), *BED), x=0, y=2880, z=540)
    parts.extend([bed_floor, bed_l, bed_r, bed_tail])

    # Headache rack with amber strobes
    rack = s3d.at(s3d.material(s3d.box("headache_rack", 2080, 80, 920), *BED), x=0, y=-620, z=540)
    parts.append(rack)
    for side, sx in [("left", -820), ("right", 820)]:
        strobe = s3d.at(s3d.material(s3d.box(f"strobe_{side}", 180, 100, 120), *AMBER), x=sx, y=-620, z=1460)
        parts.append(strobe)

    return s3d.assembly("roadtrip_dually_flatbed_hauler", *parts)
