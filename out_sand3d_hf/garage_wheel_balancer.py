"""Commercial spin-type garage wheel balancer machine seated at z=0 (1080x920x1440 mm)."""
import sand3d as s3d

COBALT = ("painted_metal", "#225496")
STEEL = ("brushed_steel", "#B8C0C8")
RED = ("painted_metal", "#C82C26")
LIGHT = ("light", "#FF3B30")
BLACK = ("painted_metal", "#14161A")


def build():
    parts = []
    base = s3d.at(s3d.material(s3d.box("balancer_base", 520, 920, 560), *COBALT), x=-280, z=0)
    parts.append(base)
    # Partitioned lead-weight tray on top
    tray = s3d.at(s3d.material(s3d.box("weight_tray", 500, 900, 90), *STEEL), x=-280, z=560)
    tray = s3d.cut(tray, s3d.at(s3d.box("tray_trench", 440, 840, 60), x=-280, z=590))
    parts.append(tray)
    for i, px in enumerate((-420, -140)):
        div = s3d.at(s3d.material(s3d.box("tray_div_%d" % i, 10, 840, 50), *COBALT), x=px, z=590)
        parts.append(div)
    # Control tower with LED readout + keypad
    tower = s3d.at(s3d.material(s3d.box("control_tower", 180, 220, 600), *COBALT), x=-410, y=350, z=650)
    display = s3d.at(s3d.material(s3d.box("balance_display", 140, 20, 120), *LIGHT), x=-410, y=230, z=1080)
    keypad = s3d.at(s3d.material(s3d.box("keypad", 120, 20, 140), *BLACK), x=-410, y=230, z=900)
    beacon = s3d.at(s3d.material(s3d.box("tower_beacon", 120, 120, 190), *LIGHT), x=-410, y=360, z=1250)
    parts += [tower, display, keypad, beacon]
    # Horizontal threaded spindle shaft protruding from the right flank
    spindle = s3d.at(s3d.material(s3d.cylinder("spindle_shaft", 80, 550), *STEEL), ry=90, x=-20, z=760)
    flange = s3d.at(s3d.material(s3d.cylinder("spindle_flange", 220, 60), *STEEL), ry=90, x=400, z=760)
    nut = s3d.at(s3d.material(s3d.cylinder("spindle_nut", 100, 80), *STEEL), ry=90, x=460, z=760)
    parts += [spindle, flange, nut]
    # Curved protective wheel-spin safety hood hinged over the shaft
    with s3d.facets(12):
        hood = s3d.material(s3d.dome("safety_hood", 560, 300), *RED)
        hood = s3d.at(hood, ry=90, x=40, z=760)
    s3d.joint("balancer_hood_hinge", hood, on=s3d.bbox(base, "+X-Z"), kind="revolute", axis="X", range=(0, 85))
    parts.append(hood)
    return s3d.assembly("garage_wheel_balancer", *parts)
