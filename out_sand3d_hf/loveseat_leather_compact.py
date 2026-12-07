"""Compact cognac leather apartment loveseat, front at -Y (1440x800x800 mm)."""
import sand3d as s3d

STEEL = ("steel", "#2E3236")
LEATHER = ("leather", "#9B562B")
LEATHER2 = ("leather", "#AD6233")


def build():
    parts = []
    # Steel sled side rails, full 800mm depth
    for i, lx in enumerate((-640, 640)):
        rail = s3d.material(s3d.box("sled_rail_%d" % i, 30, 800, 170), *STEEL)
        rail = s3d.at(rail, x=lx, z=0)
        parts.append(rail)
    # Slim leather seat box
    seat = s3d.at(s3d.material(s3d.box("seat_box", 1400, 760, 130), *LEATHER), z=160)
    seat = s3d.chamfer(seat, 20)
    parts.append(seat)
    # Angled thin leather armrests on inset struts
    for i, lx in enumerate((-665, 665)):
        strut = s3d.material(s3d.box("arm_strut_%d" % i, 106, 40, 420), *LEATHER)
        strut = s3d.at(strut, x=lx, y=320, z=164)
        strut = s3d.chamfer(strut, 12)
        parts.append(strut)
        pad = s3d.material(s3d.box("armrest_%d" % i, 110, 780, 30), *LEATHER)
        pad = s3d.at(pad, x=lx, z=534)
        pad = s3d.chamfer(pad, 12)
        parts.append(pad)
    # Leather back panel
    back = s3d.material(s3d.box("back_panel", 1180, 40, 520), *LEATHER)
    back = s3d.at(back, y=330, z=280)
    back = s3d.chamfer(back, 20)
    parts.append(back)
    # Two firm seat cushions
    for i, lx in enumerate((-330, 330)):
        cush = s3d.material(s3d.box("seat_cushion_%d" % i, 590, 600, 140), *LEATHER2)
        cush = s3d.at(cush, x=lx, y=-60, z=280)
        cush = s3d.chamfer(cush, 30)
        parts.append(cush)
    # Two channel-grooved back cushions
    for i, lx in enumerate((-330, 330)):
        bc = s3d.material(s3d.box("back_cushion_%d" % i, 590, 140, 380), *LEATHER2)
        bc = s3d.at(bc, x=lx, y=270, z=420)
        bc = s3d.chamfer(bc, 30)
        parts.append(bc)
    return s3d.assembly("loveseat_leather_compact", *parts)
