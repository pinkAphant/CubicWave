"""Skid-mounted industrial diesel backup generator (1240x2680x1780 mm).

Forklift-pocket fuel-tank skid, chamfered yellow acoustic canopy with two large
hollowed side engine bays, slatted radiator grille, roof exhaust silencer + rain
cap, rear control panel with telemetry + e-stop, two hinged louvered side doors.
"""
import sand3d as s3d

DARK = ("painted_metal", "#262A30")
YELLOW = ("painted_metal", "#E2AE1E")
STEEL = ("brushed_steel", "#9AA2AA")
GREEN = ("light", "#3BE876")
RED = ("painted_metal", "#C8282A")


def build():
    parts = []
    skid = s3d.at(s3d.material(s3d.box("skid_base", 1100, 2680, 260), *DARK), z=0)
    for y in (-800, 900):
        skid = s3d.cut(skid, s3d.at(s3d.box("fork_pocket", 1180, 300, 160), y=y, z=50))
    parts.append(skid)

    canopy = s3d.at(s3d.material(s3d.box("canopy", 1240, 2540, 1200), *YELLOW), y=20, z=260)
    canopy = s3d.chamfer(canopy, 40)
    for y0, y1 in ((-900, -40), (40, 900)):
        canopy = s3d.cut(canopy, s3d.at(s3d.box("engine_bay", 510, y1 - y0, 1040), x=375, y=(y0 + y1) / 2, z=320))
    parts.append(canopy)

    for tag, yc in (("l", -470), ("r", 470)):
        block = s3d.at(s3d.material(s3d.box("diesel_block_" + tag, 300, 660, 540), *DARK), x=400, y=yc, z=380)
        turbo = s3d.at(s3d.material(s3d.cylinder("turbocharger_" + tag, 200, 220), *DARK), x=400, y=yc, z=920)
        mount = s3d.at(s3d.material(s3d.box("engine_mount_" + tag, 140, 600, 80), *DARK), x=190, y=yc, z=600)
        parts += [block, turbo, mount]

    parts.append(s3d.at(s3d.material(s3d.box("radiator_grille", 1040, 40, 800), *DARK), y=-1270, z=420))
    for i in range(8):
        parts.append(s3d.at(s3d.material(s3d.box("grille_slat_%d" % i, 1000, 24, 50), *DARK), y=-1294, z=480 + i * 95))

    parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_silencer", 220, 240), *STEEL), y=-400, z=1400))
    parts.append(s3d.at(s3d.material(s3d.cylinder("exhaust_stack", 100, 140), *STEEL), y=-400, z=1620))
    with s3d.facets(12):
        parts.append(s3d.at(s3d.material(s3d.dome("rain_cap", 200, 60), *STEEL), y=-400, z=1720))

    parts.append(s3d.at(s3d.material(s3d.box("control_panel", 900, 40, 520), *DARK), y=1310, z=640))
    parts.append(s3d.at(s3d.material(s3d.box("telemetry_screen", 400, 20, 220), *GREEN), y=1330, z=760))
    parts.append(s3d.at(s3d.material(s3d.cylinder("emergency_stop_button", 120, 80), *RED), x=-280, y=1300, z=760, rx=90))

    for tag, yc, axis in (("l", -470, "-Z"), ("r", 470, "Z")):
        slab = s3d.at(s3d.material(s3d.box("gen_door_" + tag, 26, 700, 880), *YELLOW), x=594, y=yc, z=380)
        s3d.joint("gen_door_" + tag, slab, on=s3d.bbox(canopy, "+X-Z"), kind="revolute", axis=axis, range=(0, 110))
        parts.append(slab)
        for i in range(5):
            parts.append(s3d.at(s3d.material(s3d.box("gen_door_%s_louver_%d" % (tag, i), 30, 620, 70), *DARK), x=576, y=yc, z=500 + i * 170))

    return s3d.assembly("ind_diesel_generator", *parts)
