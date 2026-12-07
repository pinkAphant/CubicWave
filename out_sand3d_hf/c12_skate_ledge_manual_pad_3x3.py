"""C12 3000x3000x680 mm two-tier stepped concrete street manual pad seated at z=0: 200 mm base slab carrying a wide 2200x2400 lower manny pad (walk surface z=400) stepped up along +X to an 800x2400 upper grind ledge (top z=680), every grindable perimeter edge capped with brushed-steel angle iron."""
import sand3d as s3d

W, D = 3000, 3000
BASE_H = 200
LOW_TOP = 400
HIGH_TOP = 680
CONC = ("concrete", "#d6d2c6")
IRON = ("brushed_steel", "#b5bcc4")


def build():
    slab = s3d.material(s3d.box("manny_base_slab", W, D, BASE_H), *CONC)
    # lower pad: concrete body to z=360, angle-iron caps bring edges to z=400
    low = s3d.material(s3d.box("manny_lower_pad", 2200, 2400, LOW_TOP - BASE_H - 40), *CONC)
    low = s3d.at(low, x=-300, z=BASE_H)
    # upper ledge: x 0..794 fully on the lower pad, body to z=640
    high = s3d.material(s3d.box("manny_upper_ledge", 794, 2400, HIGH_TOP - LOW_TOP), *CONC)
    high = s3d.at(high, x=397, z=LOW_TOP - 40)
    parts = [slab, low, high]
    # angle-iron caps on the lower pad exposed perimeter (front, back, -X side)
    for nm, w, d, x, y in (
        ("low_front", 1388, 40, -700, -1160),
        ("low_back", 1388, 40, -700, 1160),
        ("low_side", 40, 2280, -1360, 0),
    ):
        strip = s3d.material(s3d.box("iron_%s" % nm, w, d, 40), *IRON)
        strip = s3d.at(strip, x=x, y=y, z=LOW_TOP - 40)
        parts.append(strip)
    # angle-iron caps on the upper ledge perimeter (front, back, +X side, step edge)
    for nm, w, d, x, y in (
        ("high_front", 782, 40, 397, -1160),
        ("high_back", 782, 40, 397, 1160),
        ("high_side", 40, 2280, 754, 0),
        ("high_step", 40, 2280, 40, 0),
    ):
        strip = s3d.material(s3d.box("iron_%s" % nm, w, d, 40), *IRON)
        strip = s3d.at(strip, x=x, y=y, z=HIGH_TOP - 40)
        parts.append(strip)
    return s3d.assembly("c12_skate_ledge_manual_pad_3x3", *parts)
