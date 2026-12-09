"""Heritage wooden cider press with slatted tub and rotating brass screw wheel."""
import sand3d as s3d

OAK = ("oak", "#634026")
PINE = ("pine", "#A87C48")
STEEL = ("steel", "#343A40")
BRASS = ("brass", "#C99A3B")

W, D, H = 720, 720, 1280


def build():
    parts = []
    # Four heavy oak legs (60 x 60 x 1040)
    for i, (lx, ly) in enumerate(((-300, -300), (300, -300), (-300, 300), (300, 300))):
        leg = s3d.at(s3d.material(s3d.box("press_leg_%d" % i, 60, 60, 1040), *OAK), x=lx, y=ly, z=0)
        parts.append(leg)

    # Slatted pine pressing tub (s3d.facets(10))
    with s3d.facets(10):
        tub_floor = s3d.at(s3d.material(s3d.cylinder("press_tub_floor", 560, 36), *PINE), z=1040)
        tub_wall = s3d.at(s3d.material(s3d.tube("press_tub_wall", 560, 480, 260), *PINE), z=1076)
        parts.extend([tub_floor, tub_wall])

    # Steel crosshead beam at z=1160..1220
    crosshead = s3d.at(s3d.material(s3d.box("press_crosshead_beam", 680, 120, 60), *STEEL), z=1160)
    parts.append(crosshead)

    # Rotating brass screw wheel + threaded screw shaft (z=1220..1280)
    with s3d.facets(8):
        screw_shaft = s3d.at(s3d.material(s3d.cylinder("press_screw_shaft", 48, 60), *BRASS), z=1220)
        screw_wheel = s3d.at(s3d.material(s3d.torus("press_screw_wheel", 220, 24), *BRASS), z=1240)
    screw_grp = s3d.group("press_screw_group", screw_shaft, screw_wheel)
    parts.append(s3d.joint("press_screw_spin", screw_grp, on=s3d.bbox(crosshead, "+Z"), kind="revolute", axis="Z", range=(0, 360)))

    return s3d.assembly("sd_cider_barrel_apple_press_screw", *parts)
