"""Classic heavy chrome and oxblood-leather hydraulic barber chair seated at z=0 (700x1020x1140 mm)."""
import sand3d as s3d

W, D, H = 700, 1020, 1140
CHROME = ("chrome", "#DCE2E8")
LEATHER = ("leather", "#7A1E24")
DARK = ("rubber", "#1E2024")


def build():
    parts = []
    with s3d.facets(16):
        base = s3d.at(s3d.material(s3d.cylinder("barber_base_disc", 620, 40), *CHROME), z=0)
        step = s3d.at(s3d.material(s3d.cylinder("barber_base_step", 480, 30), *CHROME), z=40)
        column = s3d.at(s3d.material(s3d.cylinder("barber_pump_column", 140, 420), *CHROME), z=70)
    parts += [base, step, column]

    # rear foot-pump: stem bridges column to pad (front = -Y)
    stem = s3d.at(s3d.material(s3d.box("barber_pump_stem", 30, 140, 30), *CHROME), y=-120, z=150)
    pad = s3d.at(s3d.material(s3d.box("barber_foot_pump_pad", 220, 90, 30), *DARK), y=-230, z=140)
    parts += [stem, pad]

    # rotating upper assembly
    upper = []
    plate = s3d.at(s3d.material(s3d.cylinder("barber_swivel_plate", 300, 40), *CHROME), z=490)
    seat = s3d.at(s3d.material(s3d.box("barber_seat", 560, 580, 130), *LEATHER), z=530)
    cushion = s3d.at(s3d.material(s3d.box("barber_seat_cushion", 520, 540, 80), *LEATHER), z=660)
    back = s3d.at(s3d.material(s3d.box("barber_backrest", 560, 90, 360), *LEATHER), y=275, z=700)
    head = s3d.at(s3d.material(s3d.box("barber_headrest", 340, 80, 80), *LEATHER), y=280, z=1060)
    upper += [plate, seat, cushion, back, head]
    for sx, tag in ((-1, "l"), (1, "r")):
        post = s3d.at(s3d.material(s3d.cylinder("barber_arm_post_" + tag, 36, 180), *CHROME), x=sx * 295, y=60, z=650)
        arm = s3d.at(s3d.material(s3d.box("barber_arm_pad_" + tag, 90, 320, 50), *LEATHER), x=sx * 305, y=-100, z=830)
        upper += [post, arm]
    for sx, tag in ((-1, "l"), (1, "r")):
        rail = s3d.at(s3d.material(s3d.box("barber_footrest_arm_" + tag, 34, 420, 30), *CHROME), x=sx * 220, y=-390, z=610)
        upper.append(rail)
    plate_foot = s3d.at(s3d.material(s3d.box("barber_footrest_plate", 500, 140, 26), *CHROME), y=-630, z=600)
    upper.append(plate_foot)
    for i in range(5):
        rib = s3d.at(s3d.material(s3d.box("barber_footrest_rib_%d" % i, 500, 12, 10), *DARK), y=-686 + i * 28, z=626)
        upper.append(rib)
    chair = s3d.group("chair_swivel_grp", *upper)
    s3d.joint("chair_swivel", chair, on=s3d.bbox(column, "+Z"), kind="revolute", axis="Z", range=(-180, 180))
    return s3d.assembly("salon_barber_chair", *parts, chair)
