"""Rolling four-drawer hospital crash cart, 740x540x1080 mm."""
import sand3d as s3d

RED = ("painted_metal", "#C82828")
CHROME = ("chrome", "#DCE4E8")
RUBBER = ("rubber", "#24282C")
WHITE = ("plastic", "#F0F3F2")
BLUE = ("plastic", "#2868A8")
GREEN = ("light", "#38F078")
WIDTH, DEPTH, HEIGHT = 740, 540, 1080


def build():
    parts = []
    cabinet = s3d.at(s3d.material(s3d.box("cabinet_back_panel", 660, 20, 720), *RED), y=220, z=110)
    frame_parts = []
    for i, x in enumerate((-320, 320)):
        frame_parts.append(s3d.at(s3d.box("cabinet_side_panel_%d" % i, 20, 440, 720), x=x, z=110))
    for i in range(5):
        frame_parts.append(s3d.at(s3d.box("cabinet_drawer_rail_%d" % i, 620, 440, 20), z=110 + i * 160))
    cabinet = s3d.join(cabinet, *frame_parts)
    parts.append(cabinet)
    for i, (x, y) in enumerate(((-285, -185), (285, -185), (-285, 185), (285, 185))):
        with s3d.facets(10):
            wheel = s3d.at(s3d.material(s3d.cylinder("caster_wheel_%d" % i, 90, 40), *RUBBER), x=x, y=y, z=45, ry=90)
        fork = s3d.at(s3d.material(s3d.box("caster_fork_%d" % i, 54, 34, 50), *CHROME), x=x, y=y, z=60)
        parts += [wheel, fork]
    for i, (x, y) in enumerate(((-335, -225), (335, -225), (-335, 225), (335, 225))):
        bumper = s3d.at(s3d.material(s3d.box("corner_bumper_%d" % i, 60, 50, 90), *RUBBER), x=x, y=y, z=750)
        parts.append(bumper)
    for i in range(4):
        z = 150 + i * 160
        tray = s3d.at(s3d.material(s3d.box("supply_drawer_box_%d" % i, 570, 390, 120), *WHITE), y=-30, z=z + 10)
        face = s3d.at(s3d.material(s3d.box("drawer_front_%d" % i, 600, 24, 140), *RED), y=-237, z=z)
        pull = s3d.at(s3d.material(s3d.box("drawer_pull_%d" % i, 230, 24, 24), *CHROME), y=-258, z=z + 68)
        drawer = s3d.group("crash_drawer_group_%d" % i, tray, face, pull)
        s3d.joint("crash_drawer_%d" % (i + 1), drawer, on=s3d.bbox(cabinet, "-Y-Z"), kind="prismatic", axis="-Y", range=(0, 340))
        parts.append(drawer)
    tray = s3d.at(s3d.material(s3d.box("top_plastic_tray", 740, 540, 30), *WHITE), z=830)
    parts.append(tray)
    for i, x in enumerate((-360, 360)):
        parts.append(s3d.at(s3d.material(s3d.box("tray_side_lip_%d" % i, 20, 540, 30), *WHITE), x=x, z=860))
    monitor = s3d.at(s3d.material(s3d.box("defibrillator_monitor", 450, 210, 180), *WHITE), x=-60, y=70, z=860)
    screen = s3d.at(s3d.material(s3d.box("ecg_screen", 260, 12, 105), *GREEN), x=-105, y=-41, z=900)
    controls = s3d.at(s3d.material(s3d.box("defibrillator_blue_controls", 70, 16, 110), *BLUE), x=90, y=-43, z=898)
    parts += [monitor, screen, controls]
    handle = s3d.material(s3d.wire("chrome_push_handle", [(-350, 150, 790), (-350, 150, 1020), (-350, -80, 1020), (-350, -80, 790)], 24), *CHROME)
    parts.append(handle)
    with s3d.facets(12):
        tank = s3d.at(s3d.material(s3d.cylinder("oxygen_tank", 80, 430), *WHITE), x=330, y=100, z=280)
        valve = s3d.at(s3d.material(s3d.cylinder("oxygen_valve", 34, 45), *CHROME), x=350, y=100, z=710)
    cradle = s3d.at(s3d.material(s3d.box("oxygen_side_cradle", 130, 150, 30), *CHROME), x=305, y=100, z=230)
    parts += [tank, valve, cradle]
    beacon = s3d.at(s3d.material(s3d.box("monitor_carry_handle", 240, 40, 40), *CHROME), x=-60, y=70, z=1040)
    parts.append(beacon)
    return s3d.assembly("clinic_medical_crash_cart", *parts)
