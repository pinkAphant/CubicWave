"""Floor-standing 480V NEMA electrical switchgear cabinet (1200x620x2120 mm).

ANSI-grey enclosure on plinth with conduit hubs, HV warning stripe, deeply hollowed
bay with copper busbars + breaker blocks, twin hinged gasketed doors with meter
bezels, red side rotary disconnect handle.
"""
import sand3d as s3d

GREY = ("painted_metal", "#7A828A")
DARK = ("painted_metal", "#2E3238")
COPPER = ("copper", "#C4723C")
RED = ("painted_metal", "#C8282A")
YELLOW = ("painted_metal", "#E8C020")
BLACK = ("painted_metal", "#1D1F22")


def axis_x(tag):
    return -240 if tag == "l" else 240


def build():
    parts = []
    parts.append(s3d.at(s3d.material(s3d.box("channel_plinth", 1180, 560, 120), *DARK), z=0))
    cabinet = s3d.at(s3d.material(s3d.box("switchgear_body", 1200, 620, 1900), *GREY), z=120)
    cabinet = s3d.cut(cabinet, s3d.at(s3d.box("bay_recess", 1140, 80, 1540), y=-320, z=250))
    cabinet = s3d.cut(cabinet, s3d.at(s3d.box("bay_cavity", 1080, 420, 1520), y=-80, z=250))
    parts.append(cabinet)

    for i, hx in enumerate((-265, 0, 265)):
        parts.append(s3d.at(s3d.material(s3d.cylinder("conduit_hub_%d" % i, 90, 160), *GREY), x=hx, z=1960))
    parts.append(s3d.at(s3d.material(s3d.box("warning_stripe", 1120, 24, 50), *YELLOW), y=-292, z=1730))

    for i, bx in enumerate((-350, 0, 350)):
        parts.append(s3d.at(s3d.material(s3d.box("copper_busbar_%d" % i, 60, 40, 1400), *COPPER), x=bx, y=126, z=316))
    parts.append(s3d.at(s3d.material(s3d.box("bus_rail", 780, 80, 60), *DARK), y=150, z=312))

    n = 0
    for bx in (-350, 0, 350):
        for j in range(4):
            parts.append(s3d.at(s3d.material(s3d.box("breaker_block_%d" % n, 180, 160, 220), *DARK), x=bx, y=86, z=430 + j * 340))
            n += 1

    doors = []
    for tag, xc, axis, corner in (("l", -268, "-Z", "-X-Z"), ("r", 268, "Z", "+X-Z")):
        slab = s3d.at(s3d.material(s3d.box("switch_door_" + tag, 524, 35, 1420), *GREY), x=xc, y=-262, z=280)
        gasket = s3d.at(s3d.material(s3d.box("door_gasket_" + tag, 480, 12, 20), *BLACK), x=xc, y=-272, z=1690)
        bezel = s3d.at(s3d.material(s3d.cylinder("meter_bezel_" + tag, 130, 24), *DARK), x=axis_x(tag), y=-260, z=1660, rx=90)
        dial = s3d.at(s3d.material(s3d.cylinder("meter_dial_" + tag, 100, 30), "light", color="#E8F0DC"), x=axis_x(tag), y=-309.5, z=1660, rx=-90)
        s3d.joint("switch_door_" + tag, slab, on=s3d.bbox(cabinet, corner), kind="revolute", axis=axis, range=(0, 110))
        parts += [slab, gasket, bezel, dial]
        doors.append(slab)

    handle = s3d.at(s3d.material(s3d.box("disconnect_handle", 44, 220, 80), *RED), x=576, z=1160)
    s3d.joint("disconnect_handle", handle, on=s3d.bbox(cabinet, "+X-Z"), kind="revolute", axis="X", range=(0, 90))
    parts.append(handle)

    return s3d.assembly("ind_electrical_switchgear", *parts)
